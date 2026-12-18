# Merchandising subscription suites in your app

**Framework**: StoreKit  
**Role**: Article

Offer a subscription that entitles a customer to your service in several of your apps, with the same StoreKit APIs that support any auto-renewable subscription.

## Overview

A subscription suite is a single product that entitles a customer to your service in each of the apps the suite includes. The customer purchases the suite once, in any of the participating apps, and the App Store entitles them in all of them. A suite differs from a subscription bundle. A subscription bundle groups two or more different subscriptions into one purchasable product, so a customer who buys it subscribes to several services at a combined price, whereas a suite delivers one service to a customer across several of your apps. For information about bundles, see [Merchandising subscription bundles in your app](./merchandising-bundles.md).

StoreKit represents a subscription suite with the same [`Product`](./product.md) it uses for every other in-app purchase, and identifies it with [`subscriptionSuite`](./product/producttype/subscriptionsuite.md). You request a subscription suite using its product identifier with [`products(for:)`](./product/products%28for%29.md), read its localized name and price from the same [`Product`](./product.md) properties, merchandise it in your own UI, and start a purchase with [`purchase(options:)`](./product/purchase%28options%29.md). A subscription suite purchase creates a transaction for the auto-renewable subscription that delivers your service in your app, and your app entitles the customer with [`productID`](./transaction/productid.md).

> ❗ **Important**:  If you merchandise a suite, it’s the only purchasable product. The subscriptions it entitles a customer to exist to deliver your service and aren’t purchasable or merchandisable on their own. So a customer can’t upgrade into a suite from an individual subscription, and they can’t leave a suite and keep one of those subscriptions. [`willUnbundle`](./product/subscriptioninfo/renewalinfo/willunbundle.md) doesn’t apply to a suite.

> **Related sessions from WWDC26**:  Session 210: [What’s new in Apple In-App Purchase](https://developer.apple.com/videos/play/wwdc2026/210/)

[`subscriptionSuite`](./product/producttype/subscriptionsuite.md) is the only type unique to subscription suites. Suites use the same properties as subscription bundles: a transaction identifies the suite with [`bundleProductID`](./transaction/bundleproductid.md) and [`bundleSubscriptionGroupID`](./transaction/bundlesubscriptiongroupid.md), and the next renewal period reports it with [`bundleProductID`](./product/subscriptioninfo/renewalinfo/bundleproductid.md) and [`bundleSubscriptionGroupID`](./product/subscriptioninfo/renewalinfo/bundlesubscriptiongroupid.md).

> **Note**:  Apple configures subscription suites and subscription bundles alike, including the apps a suite spans and the suite’s price. Neither is visible or configurable in App Store Connect. [Learn More](https://developer.apple.com/app-store/subscriptions/)

Suite support depends on two things: the SDK you build your app with, and the operating system version on the customer’s device.

- **The SDK**: Build your app with the iOS & iPadOS 27 SDK or later. Earlier SDKs don’t include the suite APIs.
- **The device**: To merchandise and purchase a suite, the customer’s device needs iOS 27 or later, iPadOS 27 or later, macOS 27 or later, tvOS 27 or later, visionOS 27 or later, or watchOS 27 or later. That’s where [`subscriptionSuite`](./product/producttype/subscriptionsuite.md) is available. On a device with an earlier version, an app built with the 27 SDK can still read the bundle properties on [`Transaction`](./transaction.md) and [`Product.SubscriptionInfo.RenewalInfo`](./product/subscriptioninfo/renewalinfo.md), such as [`bundleProductID`](./transaction/bundleproductid.md), in iOS 15 and later and the equivalent versions on other platforms. That lets your app recognize a suite the customer purchased on another device, and deliver your service from [`productID`](./transaction/productid.md). Use availability checks around code that merchandises a suite.
- **Your server**: The suite fields in the App Store Server API and App Store Server Notifications payloads don’t depend on the operating system of the customer’s device.

For exact availability, see each symbol’s reference page.

### Understand the parts of a suite

There are a few parts of a subscription suite:

- **Subscription suite, or suite product**: The single product, of type [`subscriptionSuite`](./product/producttype/subscriptionsuite.md), that a customer purchases to get your service in each app the suite spans. A suite has its own product identifier and price.
- **Service-only subscription**: The auto-renewable subscription in your app that the App Store grants a customer when they purchase the suite. Your app delivers its service based on this subscription’s product identifier, and the transaction for it contains [`bundleProductID`](./transaction/bundleproductid.md) and [`bundleSubscriptionGroupID`](./transaction/bundlesubscriptiongroupid.md). You don’t merchandise this subscription and customers can’t purchase it, so it never appears in your store UI.

Customers can buy only the suite. The service-only subscriptions inside it aren’t available as standalone purchases.

### Request a suite product

You request a suite the same way you request any other in-app purchase. Call [`products(for:)`](./product/products%28for%29.md) and pass the product identifiers you want to display, including the identifier of the suite. The App Store returns a [`Product`](./product.md) for each identifier it recognizes, and omits any identifier it doesn’t recognize instead of returning an error.

```swift
import StoreKit

let productIDs = [
    "ocean.monthly",              // An auto-renewable subscription in this app.
    "ocean.yearly",               // An auto-renewable subscription in this app.
    "oceanexplorer.suite.yearly"  // A subscription suite that includes this app.
]

let products: [Product]

do {
    products = try await Product.products(for: productIDs)
} catch {
    // Handle the error.
    return
}

// The auto-renewable subscriptions this app offers on their own.
let subscriptions = products.filter { $0.type == .autoRenewable }

// The subscription suites that include a subscription from this app.
let suites = products.filter { $0.type == .subscriptionSuite }
```

Read the [`type`](./product/type.md) property to determine what kind of in-app purchase a product represents. [`Product.ProductType`](./product/producttype.md) includes [`subscriptionSuite`](./product/producttype/subscriptionsuite.md) for a suite product, alongside [`subscriptionBundle`](./product/producttype/subscriptionbundle.md) for a bundle and [`autoRenewable`](./product/producttype/autorenewable.md) for a subscription your app sells on its own.

The rest of the [`Product`](./product.md) properties read the same on a suite as on any other product. The [`id`](./product/id.md) is the suite’s product identifier, [`displayName`](./product/displayname.md) and [`description`](./product/description.md) are its localized name and description, and [`displayPrice`](./product/displayprice.md) is its localized price. [`subscription`](./product/subscription.md) is optional, so unwrap it before you read subscription details such as [`subscriptionPeriod`](./product/subscriptioninfo/subscriptionperiod.md).

### Merchandise and complete a suite purchase

To merchandise a suite, build your own UI from the suite product’s metadata. Describe what the suite includes with its [`displayName`](./product/displayname.md), [`description`](./product/description.md), and [`displayPrice`](./product/displayprice.md), and include a description that names the apps the suite spans. The bundle sheet that [`presentMerchandising(_:from:)`](./appstore/presentmerchandising%28_,from%29-hkrd.md) and [`presentMerchandising(_:from:)`](./appstore/presentmerchandising%28_,from%29-8bblo.md) present merchandises subscription bundles only.

Purchase a suite by calling [`purchase(options:)`](./product/purchase%28options%29.md) on the suite product, just like any other product. Prepare your purchase options first — for example, [`appAccountToken(_:)`](./product/purchaseoption/appaccounttoken%28_%29.md) to associate the purchase with an account in your service — and then start the purchase.

A successful purchase returns a [`VerificationResult`](./verificationresult.md) that contains a transaction for your app’s subscription, not for the suite product. Read the transaction with [`payloadValue`](./verificationresult/payloadvalue.md), deliver the content, and call [`finish()`](./transaction/finish%28%29.md). Handle each case of [`Product.PurchaseResult`](./product/purchaseresult.md), including a purchase that stays pending until the customer takes an action such as getting Ask to Buy approval. For a complete purchase flow, see [Purchase a bundle](./merchandising-bundles.md#Purchase-a-bundle).

To handle a purchase your app doesn’t initiate, such as a renewal, a purchase the customer makes in another app in the suite, or a purchase on another device, iterate [`updates`](./transaction/updates.md).

### Identify a suite in transaction information

[`Transaction`](./transaction.md) represents the result of a purchase, and the App Store creates a new one each time the subscription renews. For a suite purchase, the transaction your app receives describes your app’s subscription: [`productID`](./transaction/productid.md) and [`subscriptionGroupID`](./transaction/subscriptiongroupid.md) are the service-only subscription’s identifiers, and [`expirationDate`](./transaction/expirationdate.md), [`purchaseDate`](./transaction/purchasedate.md), and the rest of the [Transaction properties](./transaction-properties.md) describe that subscription. Because the transaction looks like any other subscription transaction in your app, the logic your app already uses to entitle a customer works without changes.

The bundle properties identify the suite itself:

- **[`bundleProductID`](./transaction/bundleproductid.md)**: The product identifier of the suite, and the same identifier you pass to [`products(for:)`](./product/products%28for%29.md) to request the suite product. For a service-only subscription in a suite this is always populated; it’s `nil` on a transaction for a subscription your app sells directly.
- **[`bundleSubscriptionGroupID`](./transaction/bundlesubscriptiongroupid.md)**: The subscription group identifier of the suite.
- **[`bundleTransactionID`](./transaction/bundletransactionid.md) and [`bundleOriginalTransactionID`](./transaction/bundleoriginaltransactionid.md)**: The transaction identifier and the original transaction identifier of the suite purchase, as distinct from [`id`](./transaction/id.md) and [`originalID`](./transaction/originalid.md), which identify your app’s service-only subscription.

[`price`](./transaction/price.md) is the price the customer pays for the suite, not the price of your app’s subscription on its own.

```swift
func unlockContent(for transaction: Transaction) async {
    // Entitle the customer using this transaction's product identifier.
    await unlockContent(forProductID: transaction.productID)

    // A suite reports through the bundle-named properties.
    guard let suiteProductID = transaction.bundleProductID else {
        // Not a suite: a subscription this app sells directly.
        return
    }

    // The customer is entitled through a suite.
    print("""
    Suite product:       \(suiteProductID)
    Suite group:         \(transaction.bundleSubscriptionGroupID ?? "none")
    Subscription:        \(transaction.productID)
    Subscription group:  \(transaction.subscriptionGroupID ?? "none")
    """)
}
```

### Determine entitlements and subscription status

Check entitlement and status against your app’s service-only subscription, not against the suite product. Use [`currentEntitlements`](./transaction/currententitlements.md) to control access. It emits the latest transaction for each product the customer is entitled to, and for auto-renewable subscriptions it emits only those with a [`Product.SubscriptionInfo.RenewalState`](./product/subscriptioninfo/renewalstate.md) of [`subscribed`](./product/subscriptioninfo/renewalstate/subscribed.md) or [`inGracePeriod`](./product/subscriptioninfo/renewalstate/ingraceperiod.md). Because it emits transactions, a single pass over the sequence is enough to both entitle the customer and learn from [`bundleProductID`](./transaction/bundleproductid.md) whether a suite is the source of that entitlement.

For the state of the subscription group and its next renewal period, read [`Product.SubscriptionInfo.Status`](./product/subscriptioninfo/status-swift.struct.md) from [`status`](./product/subscriptioninfo/status-swift.property.md), from [`status(for:)`](./product/subscriptioninfo/status%28for%29.md) with the service-only subscription’s group identifier, or from [`status(transactionID:)`](./product/subscriptioninfo/status%28transactionid%29.md). A subscription group can hold more than one status — through Family Sharing, for example — so check every status in the array and entitle the customer when any of them reports an active subscription. For a worked example, see [Determine entitlements and subscription status](./merchandising-bundles.md#Determine-entitlements-and-subscription-status).

Run entitlement and status checks against your app’s service-only subscription, and read [`bundleProductID`](./transaction/bundleproductid.md) on the resulting transaction to learn whether the entitlement comes from a suite.

[`Product.SubscriptionInfo.RenewalInfo`](./product/subscriptioninfo/renewalinfo.md) describes the next renewal period. Like [`Transaction`](./transaction.md), it describes the subscription in your app and identifies the suite separately:

- **[`bundleProductID`](./product/subscriptioninfo/renewalinfo/bundleproductid.md)**: The product identifier of the suite the next renewal is part of.
- **[`bundleSubscriptionGroupID`](./product/subscriptioninfo/renewalinfo/bundlesubscriptiongroupid.md)**: The subscription group identifier of that suite.
- **[`bundleOriginalTransactionID`](./product/subscriptioninfo/renewalinfo/bundleoriginaltransactionid.md)**: The original transaction identifier of the suite purchase.

[`renewalPrice`](./product/subscriptioninfo/renewalinfo/renewalprice.md) is the price of the suite, and [`willAutoRenew`](./product/subscriptioninfo/renewalinfo/willautorenew.md) reports whether it renews.

> **Note**:  A suite’s subscriptions aren’t purchasable individually. So, when a customer cancels a suite it cancels all the service-only subscriptions the suite contains and [`willAutoRenew`](./product/subscriptioninfo/renewalinfo/willautorenew.md) becomes `false`.

```swift
func handleRenewal(_ renewalInfo: Product.SubscriptionInfo.RenewalInfo) {
    if renewalInfo.bundleProductID != nil, renewalInfo.willAutoRenew {
        // The suite renews, and this app stays entitled.
    } else if renewalInfo.bundleProductID != nil {
        // The customer turned off auto-renew for the suite. Entitlement ends
        // at the renewal date. Consider merchandising the suite again.
    }
}
```

Customers manage and cancel a suite in the subscription settings for their Apple Account. In iOS, iPadOS, apps built with Mac Catalyst, and visionOS, you can open those settings from your app with [`showManageSubscriptions(in:)`](./appstore/showmanagesubscriptions%28in%29.md) or [`showManageSubscriptions(in:subscriptionGroupID:)`](./appstore/showmanagesubscriptions%28in,subscriptiongroupid%29.md). Customers can also reach them in Settings, in the App Store, or at [apps.apple.com/account/subscriptions](https://apps.apple.com/account/subscriptions).

### Validate a suite purchase on your server

Every JSON Web Signature (JWS) interaction with the App Store server identifies a suite the same way [`Transaction`](./transaction.md) and [`Product.SubscriptionInfo.RenewalInfo`](./product/subscriptioninfo/renewalinfo.md) do, with the bundle identifiers. The [`JWSTransactionDecodedPayload`](../AppStoreServerAPI/jwstransactiondecodedpayload.md) and [`JWSRenewalInfoDecodedPayload`](../AppStoreServerAPI/jwsrenewalinfodecodedpayload.md) objects carry `bundleProductId` and `bundleSubscriptionGroupIdentifier`.

For the field-by-field mapping, the [App Store Server API](../AppStoreServerAPI/AppStoreServerAPI.md) endpoints that return these payloads, and the [`notificationType`](../AppStoreServerNotifications/notificationtype.md) and [`subtype`](../AppStoreServerNotifications/subtype.md) values your server receives for each customer action, see [Validate a bundle purchase on your server](./merchandising-bundles.md#Validate-a-bundle-purchase-on-your-server). For information about verifying signed payloads, see [`VerificationResult`](./verificationresult.md) and [Simplifying your implementation by using the App Store Server Library](../AppStoreServerAPI/simplifying-your-implementation-by-using-the-app-store-server-library.md).

### Test a suite in Sandbox

To test a suite in the Sandbox environment, exercise the same scenarios you test for any auto-renewable subscription: activation, cancellation, billing retry, reactivation, and refunds. For common scenarios, see [Test bundles in Sandbox](./merchandising-bundles.md#Test-bundles-in-Sandbox). For each scenario, check the values your app reads, [`productID`](./transaction/productid.md), [`bundleProductID`](./transaction/bundleproductid.md), [`bundleSubscriptionGroupID`](./transaction/bundlesubscriptiongroupid.md), and [`state`](./product/subscriptioninfo/status-swift.struct/state.md), and confirm that every app in the suite entitles the customer after a purchase in any one of them. For more information about testing in the Sandbox, see [Testing Apple In-App Purchases with sandbox](./testing-in-app-purchases-with-sandbox.md) and [Testing at all stages of development with Xcode and the sandbox](./testing-at-all-stages-of-development-with-xcode-and-the-sandbox.md).

## See Also

### Apple In-App Purchase merchandising
- [StoreKit views](./storekit-views.md)
  Display a customizable Apple In-App Purchase store using StoreKit views for SwiftUI.
- [Merchandising subscription bundles in your app](./merchandising-bundles.md)
  Offer a subscription bundle in your app with the same StoreKit APIs that support any auto-renewable subscription.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/merchandising-suites)*