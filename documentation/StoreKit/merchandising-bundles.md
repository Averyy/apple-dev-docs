# Merchandising subscription bundles in your app

**Framework**: StoreKit  
**Role**: Article

Offer a subscription bundle in your app with the same StoreKit APIs that support any auto-renewable subscription.

## Overview

A subscription bundle is a single product that groups auto-renewable subscriptions from one or more apps, and that a customer can purchase from any of the participating apps. StoreKit represents a bundle with the same [`Product`](./product.md) type it uses for an auto-renewable subscription, so most of your store code works with a bundle without any changes. You request a bundle using its product identifier with [`products(for:)`](./product/products%28for%29.md), read its name and price from the same [`Product`](./product.md) properties, merchandise it in your own UI or with [`presentMerchandising(_:from:)`](./appstore/presentmerchandising%28_,from%29-hkrd.md), and start a purchase with [`purchase(options:)`](./product/purchase%28options%29.md).

Read [`type`](./product/type.md) to identify a bundle. It’s [`subscriptionBundle`](./product/producttype/subscriptionbundle.md) for a bundle product and [`subscriptionSuite`](./product/producttype/subscriptionsuite.md) for a suite.

When a customer purchases a bundle, the App Store creates a transaction for each subscription product that your app contributes to the bundle. Those transactions carry [`bundleProductID`](./transaction/bundleproductid.md) and [`bundleSubscriptionGroupID`](./transaction/bundlesubscriptiongroupid.md), which identify the bundle. Your app entitles the customer using the product identifiers it already uses. Only read the bundle identifiers when your app needs to know whether the customer subscribes through a bundle.

> **Related sessions from WWDC26**:  Session 210: [What’s new in Apple In-App Purchase](https://developer.apple.com/videos/play/wwdc2026/210/)

> **Note**:  Apple configures the bundle subscription and its subscription group, including the bundle subscription’s `bundleProductID`, reference name, localization, price, and offers. These aren’t visible or configurable in App Store Connect. Continue to manage your products the same way whether or not they’re part of a bundle. For more information, see [Auto-renewable subscriptions](https://developer.apple.com/app-store/subscriptions/).

Bundle support depends on two things: the SDK you build your app with, and the operating system version on the customer’s device.

- **The SDK**: Build your app with the iOS & iPadOS 27 SDK or later. Earlier SDKs don’t include the bundle APIs.
- **The device**: To merchandise and purchase a bundle, the customer’s device needs iOS 27 or later, iPadOS 27 or later, macOS 27 or later, tvOS 27 or later, visionOS 27 or later, or watchOS 27 or later. That’s where [`subscriptionBundle`](./product/producttype/subscriptionbundle.md), [`bundledSubscriptions`](./product/subscriptioninfo/bundledsubscriptions.md), and [`Product.SubscriptionInfo.BundledSubscription`](./product/subscriptioninfo/bundledsubscription.md) are available. On a device with an earlier version, an app built with the 27 SDK can still read the bundle properties on [`Transaction`](./transaction.md) and [`Product.SubscriptionInfo.RenewalInfo`](./product/subscriptioninfo/renewalinfo.md), such as [`bundleProductID`](./transaction/bundleproductid.md), in iOS 15 and later and the equivalent versions on other platforms. That lets your app recognize a bundle the customer purchased on another device. Use availability checks around code that merchandises a bundle.
- **Your server**: The bundle fields in the [App Store Server API](../AppStoreServerAPI/AppStoreServerAPI.md) and [App Store Server Notifications](../AppStoreServerNotifications/AppStoreServerNotifications.md) payloads don’t depend on the operating system of the customer’s device. For more information, see [Validate a bundle purchase on your server](./merchandising-bundles.md#Validate-a-bundle-purchase-on-your-server).

For exact availability, see each symbol’s reference page.

### Understand the parts of a subscription bundle

There are a few parts of a subscription bundle:

- ***Subscription bundle*, or *bundle product***: A single purchasable product ([`subscriptionBundle`](./product/producttype/subscriptionbundle.md)) that groups auto-renewable subscriptions from one or more apps. A bundle has its own product identifier, its own subscription group, and its own price.
- ***Leaf subscription***: An individual auto-renewable subscription that a customer purchases as part of a bundle. Your app delivers its service based on the leaf subscription’s product identifier. A leaf subscription’s transaction contains [`bundleProductID`](./transaction/bundleproductid.md) and [`bundleSubscriptionGroupID`](./transaction/bundlesubscriptiongroupid.md).
- ***Standalone subscription***: The same auto-renewable subscription when a customer purchases it directly in your app.

A leaf subscription and a standalone subscription are the same product; the only difference is how the customer makes the purchase. Each app keeps its subscriptions in its own subscription group. A bundle packages subscriptions from the participating apps and sells them as a single product in a subscription group of its own.

### Request bundle product information

Request a bundle’s product information the same way you request a [`Product`](./product.md) instance for any other in-app purchase: call [`products(for:)`](./product/products%28for%29.md) and pass the product identifiers you want to display, including the identifier of the bundle alongside the identifiers of the subscriptions your app sells on its own. The App Store returns a [`Product`](./product.md) for each identifier it recognizes, and omits any identifier it doesn’t recognize instead of returning an error. For more information, see [`products(for:)`](./product/products%28for%29.md).

Separate the products you get back by [`type`](./product/type.md) to decide what to merchandise where:

```swift
let subscriptions = appProducts.filter { $0.type == .autoRenewable }
let bundles = appProducts.filter { $0.type == .subscriptionBundle }
```

Like an auto-renewable subscription, a bundle product has subscription information in [`subscription`](./product/subscription.md). Read [`subscriptionPeriod`](./product/subscriptioninfo/subscriptionperiod.md) for the bundle’s duration, and [`subscriptionGroupID`](./product/subscriptioninfo/subscriptiongroupid.md) for the bundle’s subscription group. [`subscription`](./product/subscription.md) is `nil` for products that aren’t auto-renewable subscriptions, subscription bundles, or subscription suites.

### Read the subscriptions in a bundle

The following [`Product`](./product.md) properties read the same on a bundle product as on a standalone subscription:

- **[`id`](./product/id.md)**: The product identifier of the bundle; the same identifier you pass to [`products(for:)`](./product/products%28for%29.md).
- **[`displayName`](./product/displayname.md)**: The localized name of the bundle.
- **[`description`](./product/description.md)**: The localized description of the bundle.
- **[`displayPrice`](./product/displayprice.md)**: The localized price of the bundle in the customer’s current storefront. To calculate with the price, use [`price`](./product/price.md) and format it with [`priceFormatStyle`](./product/priceformatstyle.md).
- **[`subscription`](./product/subscription.md)**: The subscription information for the bundle, including its duration.

A bundle contains two or more subscriptions. To list them, and to show how much a customer saves by subscribing to the bundle instead of subscribing to each standalone subscription, read [`bundledSubscriptions`](./product/subscriptioninfo/bundledsubscriptions.md) on the bundle’s subscription information instead of assembling that information yourself. The array contains a [`Product.SubscriptionInfo.BundledSubscription`](./product/subscriptioninfo/bundledsubscription.md) for each leaf subscription in the bundle, and is empty for every product type other than [`subscriptionBundle`](./product/producttype/subscriptionbundle.md).

Each [`Product.SubscriptionInfo.BundledSubscription`](./product/subscriptioninfo/bundledsubscription.md) provides the leaf subscription’s identifier, price, and subscription group:

- **[`id`](./product/subscriptioninfo/bundledsubscription/id.md)**: The product identifier of the leaf subscription.
- **[`displayName`](./product/subscriptioninfo/bundledsubscription/displayname.md)**: The localized name of the leaf subscription.
- **[`description`](./product/subscriptioninfo/bundledsubscription/description.md)**: The localized description of the leaf subscription.
- **[`price`](./product/subscriptioninfo/bundledsubscription/price.md)**: The price of the leaf subscription, in the currency of the customer’s storefront.
- **[`displayPrice`](./product/subscriptioninfo/bundledsubscription/displayprice.md)**: The price of the leaf subscription, as a localized string.
- **[`isFamilyShareable`](./product/subscriptioninfo/bundledsubscription/isfamilyshareable.md)**: A Boolean value that indicates whether the leaf subscription supports Family Sharing.
- **[`subscriptionGroupID`](./product/subscriptioninfo/bundledsubscription/subscriptiongroupid.md)**: The identifier of the subscription group that contains the leaf subscription.
- **[`subscriptionGroupDisplayName`](./product/subscriptioninfo/bundledsubscription/subscriptiongroupdisplayname.md)**: The localized name of the subscription group that contains the leaf subscription.
- **[`subscriptionGroupLevel`](./product/subscriptioninfo/bundledsubscription/subscriptiongrouplevel.md)**: The level of the leaf subscription within its subscription group in the app that offers it, not within the bundle.

A [`Product.SubscriptionInfo.BundledSubscription`](./product/subscriptioninfo/bundledsubscription.md) doesn’t include the leaf subscription’s duration or product type. A bundle and the leaf subscriptions it contains have the same duration, so read [`subscriptionPeriod`](./product/subscriptioninfo/subscriptionperiod.md) on the bundle product to get it. [`products(for:)`](./product/products%28for%29.md) only returns products configured for the app that calls it, so your app can request its own [`Product`](./product.md), but not one that belongs to another app in the bundle. Build your bundle UI from [`Product.SubscriptionInfo.BundledSubscription`](./product/subscriptioninfo/bundledsubscription.md) rather than from requests for each leaf subscription’s [`Product`](./product.md) information.

The following example lists the subscriptions in a bundle and calculates the savings the bundle represents:

```swift
func describe(_ bundle: Product) {
    guard bundle.type == .subscriptionBundle,
          let subscriptionInfo = bundle.subscription else {
        return
    }

    // The individual subscriptions the bundle contains.
    for leaf in subscriptionInfo.bundledSubscriptions {
        print("\(leaf.displayName): \(leaf.displayPrice)")
    }

    // The amount the customer saves by subscribing to the bundle.
    let individually = subscriptionInfo.bundledSubscriptions.reduce(Decimal.zero) { $0 + $1.price }
    let savings = individually - bundle.price
    print("Save \(savings.formatted(bundle.priceFormatStyle))")
}
```

### Present the bundle sheet to merchandise bundles

To present a bundle sheet that merchandises your bundles and completes the purchase, use [`presentMerchandising(_:from:)`](./appstore/presentmerchandising%28_,from%29-hkrd.md) — or [`presentMerchandising(_:from:)`](./appstore/presentmerchandising%28_,from%29-8bblo.md) in macOS. Pass an [`subscriptionBundle(_:)`](./appstoremerchandisingkind/subscriptionbundle%28_%29.md) with the bundle’s subscription group identifier, not its product identifier, to the `presentMerchandising(_:from:)` method. The sheet merchandises subscription bundles only.

If you offer more than one bundle tier, the sheet presents your bundles together and personalizes what it shows. When the customer already subscribes to one of the products in those bundles, the sheet highlights the bundle that’s most relevant to them. Personalization applies only when you offer multiple bundle tiers.

Presenting the sheet returns an [`AppStoreMerchandisingKind.PresentationResult`](./appstoremerchandisingkind/presentationresult.md). A result of [`AppStoreMerchandisingKind.PresentationResult.dismissed`](./appstoremerchandisingkind/presentationresult/dismissed.md) means the customer closed the sheet. [`AppStoreMerchandisingKind.PresentationResult.purchaseCompleted(_:)`](./appstoremerchandisingkind/presentationresult/purchasecompleted%28_%29.md) carries a [`Product.PurchaseResult`](./product/purchaseresult.md) that you handle the same way you handle the result of [`purchase(options:)`](./product/purchase%28options%29.md).

```swift
import StoreKit

// Pass the subscription group identifier of the bundle.
let kind = AppStoreMerchandisingKind.subscriptionBundle("20000888")

do {
    let result = try await AppStore.presentMerchandising(kind, from: viewController)

    switch result {
    case .purchaseCompleted(let purchaseResult):
        // Handle the purchase result the same way you handle the result
        // of Product.purchase(options:).
        handlePurchaseResult(purchaseResult)
    case .dismissed:
        // The customer closed the sheet.
        break
    @unknown default:
        break
    }
} catch {
    // The sheet can't be presented. Handle the error.
}
```

> **Note**:  The bundle sheet isn’t available in visionOS or watchOS. On those platforms, use [`subscriptionBundle`](./product/producttype/subscriptionbundle.md) to identify a bundle product, and merchandise and sell it in UI of your own.

### Purchase a bundle

Purchase a bundle by calling [`purchase(options:)`](./product/purchase%28options%29.md) on the bundle product, just like any other product. Prepare your purchase options first — for example, [`appAccountToken(_:)`](./product/purchaseoption/appaccounttoken%28_%29.md) to associate the purchase with an account in your service — and then start the purchase.

```swift
do {
    let result = try await bundle.purchase(options: [.appAccountToken(accountToken)])

    switch result {
    case .success(let verificationResult):
        // The transaction is for this app's subscription, not for the bundle.
        let transaction = try verificationResult.payloadValue
        await unlockContent(for: transaction)
        await transaction.finish()
    case .pending:
        // The purchase requires an action from the customer, such as
        // Ask to Buy approval, before it completes.
        break
    case .userCancelled:
        break
    @unknown default:
        break
    }
} catch {
    // The purchase failed. Handle the error.
}
```

A successful purchase returns a [`VerificationResult`](./verificationresult.md) that contains the transaction. Read the transaction with [`payloadValue`](./verificationresult/payloadvalue.md), deliver the content, and call [`finish()`](./transaction/finish%28%29.md) — the same steps you take for a standalone subscription. Finishing the transaction matters as much for a bundle as for any other product. An unfinished transaction indicates to the App Store that your app hasn’t delivered what the customer paid for, and the App Store reminds the customer about it. So, finish each transaction after you deliver its service from your app with [`finish()`](./transaction/finish%28%29.md) or from your server with [`Finish Transaction`](../AppStoreServerAPI/finish-transaction.md). For more information, see [Implementing a store in your app using the StoreKit API](./implementing-a-store-in-your-app-using-the-storekit-api.md). To handle a purchase your app doesn’t initiate, such as a renewal, or a purchase the customer makes on another device or in the App Store, iterate [`updates`](./transaction/updates.md).

### Identify a bundle in transaction information

A [`Transaction`](./transaction.md) represents the result of a purchase, and the App Store creates a new one each time a subscription renews. A transaction with a non-`nil` [`bundleProductID`](./transaction/bundleproductid.md) indicates that the customer subscribes through a bundle. [`productType`](./transaction/producttype.md) reports the kind of product the customer receives — for a bundle purchase, your app’s auto-renewable subscription — and not that a bundle is the source of it; [`subscriptionBundle`](./product/producttype/subscriptionbundle.md) describes the bundle product you merchandise, which you read from [`type`](./product/type.md).

For a bundle purchase, the transaction your app receives describes your app’s subscription: [`productID`](./transaction/productid.md) and [`subscriptionGroupID`](./transaction/subscriptiongroupid.md) are the leaf subscription’s identifiers, and [`expirationDate`](./transaction/expirationdate.md), [`purchaseDate`](./transaction/purchasedate.md), and the rest of the [Transaction properties](./transaction-properties.md) describe that subscription. Because the transaction otherwise looks like any other subscription transaction in your app, the logic your app already uses to entitle a customer works without changes. To handle a customer who upgrades into the bundle from your standalone subscription, see [Handle upgrading a subscription to a bundle](./merchandising-bundles.md#Handle-upgrading-a-subscription-to-a-bundle).

When [`bundleProductID`](./transaction/bundleproductid.md) is non-`nil`, the [`price`](./transaction/price.md) is the price of the bundle rather than of your app’s subscription. When [`bundleProductID`](./transaction/bundleproductid.md) is `nil`, the customer purchased the subscription on its own, and [`price`](./transaction/price.md) is that subscription’s price.

For example, App A and App B each offer a yearly subscription for $59.99, and those subscriptions are also available as part of a subscription bundle that costs $99.99. When a customer opens App A and subscribes to the bundle, each app receives its own transaction that describes only its own subscription. However, the [`price`](./transaction/price.md) in both transactions is $99.99, the price of the bundle. App A and App B both have a transaction that reports the full bundle price, not a share of it, so don’t sum [`price`](./transaction/price.md) across your apps to calculate revenue.

When a customer subscribes through a bundle, the [`Transaction`](./transaction.md) has the following properties:

- **[`bundleProductID`](./transaction/bundleproductid.md)**: The product identifier of the bundle the transaction belongs to. The same identifier you pass to [`products(for:)`](./product/products%28for%29.md) to request the bundle. This value is `nil` when the customer purchases a standalone subscription.
- **[`bundleSubscriptionGroupID`](./transaction/bundlesubscriptiongroupid.md)**: The subscription group identifier of the bundle the transaction belongs to. This is the identifier you pass to [`subscriptionBundle(_:)`](./appstoremerchandisingkind/subscriptionbundle%28_%29.md) to present the bundle sheet.
- **[`bundleTransactionID`](./transaction/bundletransactionid.md) and [`bundleOriginalTransactionID`](./transaction/bundleoriginaltransactionid.md)**: The transaction identifier and the original transaction identifier of the bundle purchase. Distinct from [`id`](./transaction/id.md) and [`originalID`](./transaction/originalid.md), which identify a leaf subscription.

The following example delivers content based on the [`productID`](./transaction/productid.md), and checks whether the [`bundleProductID`](./transaction/bundleproductid.md) is non-`nil` to determine whether to print information specific to the subscription bundle:

```swift
func unlockContent(for transaction: Transaction) async {
    // Entitle the customer to this app's subscription, using the same product
    // identifier whether they purchased it on its own or as part of a bundle.
    await unlockContent(forProductID: transaction.productID)

    guard let bundleProductID = transaction.bundleProductID else {
        // The customer purchased the subscription on its own.
        return
    }

    // The customer is entitled through a bundle. Each app's transaction
    // reports the full bundle price, not a share of it, so don't sum the
    // price across your apps to calculate revenue.
    print("""
    Bundle product:      \(bundleProductID)
    Bundle group:        \(transaction.bundleSubscriptionGroupID ?? "none")
    Subscription:        \(transaction.productID)
    Subscription group:  \(transaction.subscriptionGroupID ?? "none")
    Price of the bundle: \(transaction.price ?? 0)
    """)
}
```

### Handle upgrading a subscription to a bundle

A customer who is already subscribed to your subscription can upgrade to the bundle by purchasing the bundle product the same way a new customer does. The change takes effect immediately: the App Store creates a new transaction for your app’s subscription that carries [`bundleProductID`](./transaction/bundleproductid.md) and refunds and revokes the transaction for the standalone purchase. Both transactions have the same [`productID`](./transaction/productid.md) and the same [`subscriptionGroupID`](./transaction/subscriptiongroupid.md). The revoked transaction also has a [`revocationDate`](./transaction/revocationdate.md). For the notifications your server receives for an upgrade, see [Validate a bundle purchase on your server](./merchandising-bundles.md#Validate-a-bundle-purchase-on-your-server).

> ❗ **Important**:  If your app drops a customer’s access whenever it receives a transaction that has a [`revocationDate`](./transaction/revocationdate.md) from [`updates`](./transaction/updates.md), it might remove access for a customer who just upgraded. Use [`currentEntitlements`](./transaction/currententitlements.md) to control access, which emits the current transaction for your app’s subscription. If you need to tell an upgrade apart from a refund the customer requested, read [`revocationReason`](./transaction/revocationreason-swift.property.md) and check for [`upgradedToBundle`](./transaction/revocationreason-swift.struct/upgradedtobundle.md).

After a customer upgrades to a subscription bundle, your app’s subscription group holds two transactions. [`status`](./product/subscriptioninfo/status-swift.property.md) returns a status for each transaction: one in the [`revoked`](./product/subscriptioninfo/renewalstate/revoked.md) state for the standalone subscription transaction, and one in the [`subscribed`](./product/subscriptioninfo/renewalstate/subscribed.md) state for the subscription bundle transaction. Check every status in the array, and entitle the customer when any of them reports an active subscription.

### Detect when a subscription leaves a bundle

[`Product.SubscriptionInfo.RenewalInfo`](./product/subscriptioninfo/renewalinfo.md) describes the next renewal period, and, like [`Transaction`](./transaction.md), it describes your app’s subscription and identifies the bundle separately:

- **[`bundleProductID`](./product/subscriptioninfo/renewalinfo/bundleproductid.md)**: The product identifier of the bundle that the next renewal is part of, or `nil` if the subscription renews on its own.
- **[`bundleSubscriptionGroupID`](./product/subscriptioninfo/renewalinfo/bundlesubscriptiongroupid.md)**: The subscription group identifier of the bundle that the next renewal is part of.
- **[`willUnbundle`](./product/subscriptioninfo/renewalinfo/willunbundle.md)**: A Boolean value that indicates whether the subscription leaves the bundle at the next renewal and renews as a standalone product.
- **[`bundleOriginalTransactionID`](./product/subscriptioninfo/renewalinfo/bundleoriginaltransactionid.md)**: The original transaction identifier of the bundle purchase.

As with [`price`](./transaction/price.md), one renewal property describes the bundle rather than the leaf subscription: [`renewalPrice`](./product/subscriptioninfo/renewalinfo/renewalprice.md) is the bundle’s price while the subscription renews as part of the bundle. After the customer unbundles, the next renewal reports your subscription’s standalone price.

[`willUnbundle`](./product/subscriptioninfo/renewalinfo/willunbundle.md) is what distinguishes *unbundling* from an ordinary cancellation. In both cases the bundle stops auto-renewing and [`willAutoRenew`](./product/subscriptioninfo/renewalinfo/willautorenew.md) is `false` for the bundle, but only unbundling sets [`willUnbundle`](./product/subscriptioninfo/renewalinfo/willunbundle.md) to `true`. When a customer unbundles, your app’s subscription takes over at the next renewal date at its standalone price, and the customer keeps access to your content. For the notifications your server receives when a customer unbundles, and when that change takes effect, see [Validate a bundle purchase on your server](./merchandising-bundles.md#Validate-a-bundle-purchase-on-your-server).

A customer can also move between bundle tiers. An upgrade to a higher tier takes effect immediately; a downgrade takes effect at the next renewal date. While a downgrade is pending, [`bundleProductID`](./transaction/bundleproductid.md) is the bundle the customer has now and [`bundleProductID`](./product/subscriptioninfo/renewalinfo/bundleproductid.md) is the bundle the subscription renews into, and [`autoRenewPreference`](./product/subscriptioninfo/renewalinfo/autorenewpreference.md) is your app’s subscription in that bundle. Compare the two bundle identifiers to detect a pending tier change.

```swift
func handleRenewal(_ renewalInfo: Product.SubscriptionInfo.RenewalInfo,
                   for transaction: Transaction) {
    if renewalInfo.willUnbundle {
        // The customer left the bundle. At the next renewal date, this app's
        // subscription renews on its own and the bundle expires.
    } else if let next = renewalInfo.bundleProductID,
              next != transaction.bundleProductID {
        // The customer changed bundle tiers. A downgrade takes effect at the
        // next renewal date.
    } else if renewalInfo.bundleProductID != nil {
        // The subscription renews as part of the bundle.
    } else if !renewalInfo.willAutoRenew {
        // The customer turned off auto-renew. Consider merchandising an offer.
    }
}
```

Customers can unbundle a subscription in the subscription settings for their Apple Account. In iOS, iPadOS, Mac Catalyst, and visionOS, you can display a customer’s Apple Account subscription settings in your app with [`showManageSubscriptions(in:)`](./appstore/showmanagesubscriptions%28in%29.md) or [`showManageSubscriptions(in:subscriptionGroupID:)`](./appstore/showmanagesubscriptions%28in,subscriptiongroupid%29.md). Otherwise, customers can reach their subscription settings in Settings, in the App Store, or at [apps.apple.com/account/subscriptions](https://apps.apple.com/account/subscriptions).

> ⚠️ **Warning**: Don’t build an unbundling flow into your app. While a customer subscribes through a bundle in your app, the only change they can make in your app is an upgrade or a downgrade to another bundle in the same subscription group. Offering them one of the individual subscriptions the bundle contains, or any other subscription in that same subscription group, causes the purchase to fail.

### Determine entitlements and subscription status

Check entitlement and status against your app’s subscription, not against the bundle product. The transaction for a bundle purchase carries the leaf subscription’s identifiers, as described in [Identify a bundle in transaction information](./merchandising-bundles.md#Identify-a-bundle-in-transaction-information). Use those identifiers with the following APIs:

- **[`currentEntitlements`](./transaction/currententitlements.md)**: The asynchronous sequence to use to control access. It emits the latest transaction for each product the customer is entitled to, and for auto-renewable subscriptions it emits only those with a [`Product.SubscriptionInfo.RenewalState`](./product/subscriptioninfo/renewalstate.md) of [`subscribed`](./product/subscriptioninfo/renewalstate/subscribed.md) or [`inGracePeriod`](./product/subscriptioninfo/renewalstate/ingraceperiod.md). Products the App Store refunds or revokes don’t appear at all.
- **[`Product.SubscriptionInfo.Status`](./product/subscriptioninfo/status-swift.struct.md)**: The type that reports the state of a subscription group and its next renewal period. A status carries the renewal state in [`state`](./product/subscriptioninfo/status-swift.struct/state.md), the group’s latest transaction in [`transaction`](./product/subscriptioninfo/status-swift.struct/transaction.md), and the signed renewal information in [`renewalInfo`](./product/subscriptioninfo/status-swift.struct/renewalinfo.md).
- **[`latestTransaction`](./product/latesttransaction.md)**: The most recent transaction for a product, or `nil` if the customer never purchased it. It doesn’t filter on renewal state, so an expired subscription still returns a transaction. Use it to learn whether a customer ever purchased a product, not as an entitlement check.

Because [`currentEntitlements`](./transaction/currententitlements.md) emits transactions, a single pass over the sequence is enough to entitle the customer on [`productID`](./transaction/productid.md) and to learn from [`bundleProductID`](./transaction/bundleproductid.md) whether a bundle is the source of that entitlement. A subscription in the [`inBillingRetryPeriod`](./product/subscriptioninfo/renewalstate/inbillingretryperiod.md) state is absent from the sequence; a subscription in a billing grace period has a state of [`inGracePeriod`](./product/subscriptioninfo/renewalstate/ingraceperiod.md) and does appear.

[`Product.SubscriptionInfo.RenewalInfo`](./product/subscriptioninfo/renewalinfo.md) is the only place that reports [`willUnbundle`](./product/subscriptioninfo/renewalinfo/willunbundle.md), along with the bundle identifiers for the next renewal and details such as [`willAutoRenew`](./product/subscriptioninfo/renewalinfo/willautorenew.md) and [`gracePeriodExpirationDate`](./product/subscriptioninfo/renewalinfo/graceperiodexpirationdate.md). Get a status from [`status`](./product/subscriptioninfo/status-swift.property.md), from [`status(for:)`](./product/subscriptioninfo/status%28for%29.md) with the leaf subscription’s group identifier, or from [`status(transactionID:)`](./product/subscriptioninfo/status%28transactionid%29.md) with the [`id`](./transaction/id.md) of a transaction you already have.

> ❗ **Important**:  Don’t build logic that depends on the result of an entitlement or status query for a bundle product, or for a bundle’s subscription group. Run those checks against your app’s own [`id`](./product/id.md), and read [`bundleProductID`](./transaction/bundleproductid.md) on the resulting transaction to learn whether the entitlement comes from a bundle.

The following example determines the customer’s status from your app’s subscription, and whether that status comes from a bundle:

```swift
enum SubscriptionState {
    case notSubscribed
    case subscribed(willRenew: Bool, throughBundle: Bool)
}

func state(of product: Product) async throws -> SubscriptionState {
    // Statuses apply to the whole subscription group, and there can be more
    // than one — for example, the standalone subscription the App Store
    // revoked when the customer upgraded to a bundle, or access through
    // Family Sharing. Check every status in the array.
    for status in try await product.subscription?.status ?? [] {
        let transaction = try status.transaction.payloadValue
        let renewalInfo = try status.renewalInfo.payloadValue

        // A bundle purchase populates the bundle product identifier on the
        // transaction for this app's subscription.
        let throughBundle = transaction.bundleProductID != nil

        switch status.state {
        case .subscribed, .inGracePeriod:
            return .subscribed(willRenew: renewalInfo.willAutoRenew,
                               throughBundle: throughBundle)
        case .inBillingRetryPeriod where renewalInfo.gracePeriodExpirationDate != nil:
            return .subscribed(willRenew: renewalInfo.willAutoRenew,
                               throughBundle: throughBundle)
        default:
            // Expired and revoked subscriptions, and any state you don't
            // recognize, don't entitle the customer on their own. Keep
            // checking the remaining statuses in the group.
            continue
        }
    }

    // No status in the group entitles the customer.
    return .notSubscribed
}
```

To keep the customer’s entitlement current while your app runs, iterate [`updates`](./transaction/updates.md) for transactions, including renewals and purchases that occur outside your app, and [`updates`](./product/subscriptioninfo/status-swift.struct/updates.md) for changes to subscription status. Start both listeners as soon as your app launches. For more information, see [Implementing a store in your app using the StoreKit API](./implementing-a-store-in-your-app-using-the-storekit-api.md).

### Choose what to merchandise to a subscriber

Use the customer’s status to decide what to merchandise, the same way you decide between the durations of a subscription:

- If the customer isn’t subscribed, merchandise your subscriptions and your bundles, and let them purchase any of them.
- If the customer subscribes to your subscription on its own, merchandise the bundle as an upgrade. Use [`bundledSubscriptions`](./product/subscriptioninfo/bundledsubscriptions.md) to show what the bundle adds and how much it saves.
- If the customer already subscribes through a bundle, merchandise only your other bundle tier, and don’t merchandise the individual subscriptions or other duration variants — a purchase of any subscription in the bundle’s subscription group fails. Give them a way to see every plan: in iOS, iPadOS, Mac Catalyst, and visionOS, present the manage subscriptions sheet with [`showManageSubscriptions(in:)`](./appstore/showmanagesubscriptions%28in%29.md); in tvOS, point them to Settings > Users and Accounts > Subscriptions.

### Validate a bundle purchase on your server

Every JWS interaction with the App Store server identifies the bundle the same way [`Transaction`](./transaction.md) and [`Product.SubscriptionInfo.RenewalInfo`](./product/subscriptioninfo/renewalinfo.md) do. The decoded [`JWSTransactionDecodedPayload`](../AppStoreServerAPI/jwstransactiondecodedpayload.md) and [`JWSRenewalInfoDecodedPayload`](../AppStoreServerAPI/jwsrenewalinfodecodedpayload.md) objects for a bundle purchase contain two additional fields:

| StoreKit property | JWSTransaction field | Description |
| --- | --- | --- |
| [`bundleProductID`](./transaction/bundleproductid.md) | `bundleProductId` | The product identifier of the bundle. |
| [`bundleSubscriptionGroupID`](./transaction/bundlesubscriptiongroupid.md) | `bundleSubscriptionGroupIdentifier` | The subscription group identifier of the bundle. |

On device, your app reads the same values from [`bundleProductID`](./transaction/bundleproductid.md) and [`bundleSubscriptionGroupID`](./transaction/bundlesubscriptiongroupid.md). They appear wherever the App Store sends a decoded transaction or renewal information payload — in the [`App Store Server Notifications V2`](../AppStoreServerNotifications/app-store-server-notifications-v2.md) notification types that carry those payloads, and in the responses of the following endpoints:

- [`Get Transaction Info`](../AppStoreServerAPI/get-transaction-info.md)
- [`Get Transaction History`](../AppStoreServerAPI/get-transaction-history.md)
- [`Get All Subscription Statuses`](../AppStoreServerAPI/get-all-subscription-statuses.md)
- [`Look Up Order ID`](../AppStoreServerAPI/look-up-order-id.md)
- [`Get Refund History`](../AppStoreServerAPI/get-refund-history.md)
- [`Get Notification History`](../AppStoreServerAPI/get-notification-history.md)

A bundle plan change creates a new original transaction identifier: the bundle subscription has a different `originalTransactionId` from the standalone subscription it replaces, and from the standalone subscription that resumes after unbundling. The new transaction carries `previousOriginalTransactionId` with the identifier it replaces. If your server keys subscriber records on `originalTransactionId`, follow `previousOriginalTransactionId` to link the records across a bundle plan change.

The renewal information payload reports unbundling with the same signal your app reads: `willUnbundle` is `true`, and `autoRenewStatus` is `0` for the bundle. No distinct `autoRenewStatus` value indicates unbundling, so check `willUnbundle` to distinguish it from a cancellation.

The following table lists the [`notificationType`](../AppStoreServerNotifications/notificationtype.md) and [`subtype`](../AppStoreServerNotifications/subtype.md) values your server receives for each bundle scenario. Each of these notifications describes your app’s subscription; `bundleProductId` tells you whether that subscription is part of a bundle.

| Customer action | Notifications your server receives |
| --- | --- |
| Purchases the bundle | `SUBSCRIBED` with the `INITIAL_BUY` subtype. |
| Upgrades to the bundle from your standalone subscription | `SUBSCRIBED` with the `BUNDLE_PLAN_CHANGE` subtype for the bundle, and `REFUND` with the `BUNDLE_PLAN_CHANGE` subtype for the standalone subscription. |
| Changes to another bundle tier | `DID_CHANGE_RENEWAL_PREF` with the `UPGRADE` or `DOWNGRADE` subtype. |
| Unbundles | `DID_CHANGE_RENEWAL_STATUS` with the `BUNDLE_PLAN_CHANGE` subtype, and `willUnbundle` set to `true`. |
| Unbundling takes effect at the renewal date | `SUBSCRIBED` with the `BUNDLE_PLAN_CHANGE` subtype for your standalone subscription, and `EXPIRED` with the `BUNDLE_PLAN_CHANGE` subtype for the bundle. |
| Cancels the bundle | `DID_CHANGE_RENEWAL_STATUS` with the `AUTO_RENEW_DISABLED` subtype, and `EXPIRED` with the `VOLUNTARY` subtype at the end of the period. |

Two field values in those notifications are new for bundles, and neither means the customer canceled their subscription. A `revocationReason` of `2` on the refunded standalone transaction indicates a plan change rather than a refund the customer requested, and an `expirationIntent` of `6` on the expired bundle indicates the subscription renews as a standalone product.

For information about verifying signed payloads on your server, see [`VerificationResult`](./verificationresult.md) and [Simplifying your implementation by using the App Store Server Library](../AppStoreServerAPI/simplifying-your-implementation-by-using-the-app-store-server-library.md).

### Test bundles in Sandbox

Testing subscription bundles requires Xcode 27 or later. Test the following scenarios in the Sandbox environment. For more information, see [Testing Apple In-App Purchases with sandbox](./testing-in-app-purchases-with-sandbox.md) and [Testing at all stages of development with Xcode and the sandbox](./testing-at-all-stages-of-development-with-xcode-and-the-sandbox.md).

Start by confirming that a bundle behaves like any other product in your store:

- Request the bundle along with your other products, as described in [Request bundle product information](./merchandising-bundles.md#Request-bundle-product-information). See [Testing fetching product identifiers](./testing-fetching-product-identifiers.md), [Testing invalid product identifier handling](./testing-invalid-product-identifier-handling.md), and [Testing a product request](./testing-a-product-request.md).
- Purchase the bundle, as described in [Purchase a bundle](./merchandising-bundles.md#Purchase-a-bundle). See [Testing an interrupted purchase](./testing-an-interrupted-purchase.md) and [Testing purchases made outside your app](./testing-purchases-made-outside-your-app.md).
- Confirm your app entitles a bundle subscriber, and that it merchandises the right products to them, as described in [Choose what to merchandise to a subscriber](./merchandising-bundles.md#Choose-what-to-merchandise-to-a-subscriber).

Then test the subscription lifecycle:

- **Activation**: Test subscribing to the bundle, and detecting a bundle purchase that occurs outside your app.
- **Plan change**: Test upgrading to the bundle from a standalone subscription, upgrading and downgrading between bundle tiers, and unbundling to a standalone subscription.
- **Cancellation**: Test canceling the bundle, canceling during billing retry, and canceling during billing retry with a billing grace period. See [Testing disabling auto-renew](./testing-disabling-auto-renew.md).
- **Billing retry**: Test renewing from billing retry, entering a billing grace period, and exiting a billing grace period. See [Testing failing subscription renewals and Apple In-App Purchases](./testing-failing-subscription-renewals-and-in-app-purchases.md).
- **Reactivation**: Test reactivating the bundle, and reactivating with an upgrade or a downgrade to or from a bundle.
- **Refund**: Test requesting a refund, and handling a declined refund. See [Testing refund requests](./testing-refund-requests.md).

> **Note**:  A customer refunds the bundle itself, not one of the individual subscriptions it contains, because they paid for the bundle as a single product. Refund requests support bundles in the Sandbox environment as well as in production, so you can exercise your refund handling against a bundle purchase. See [`beginRefundRequest(in:)`](./transaction/beginrefundrequest%28in%29-9k0pj.md).

For each scenario, check the values your app reads — [`bundleProductID`](./transaction/bundleproductid.md), [`bundleSubscriptionGroupID`](./transaction/bundlesubscriptiongroupid.md), [`willUnbundle`](./product/subscriptioninfo/renewalinfo/willunbundle.md), and [`state`](./product/subscriptioninfo/status-swift.struct/state.md) — and the notifications your server receives.

## See Also

### Apple In-App Purchase merchandising
- [StoreKit views](./storekit-views.md)
  Display a customizable Apple In-App Purchase store using StoreKit views for SwiftUI.
- [Merchandising subscription suites in your app](./merchandising-suites.md)
  Offer a subscription that entitles a customer to your service in several of your apps, with the same StoreKit APIs that support any auto-renewable subscription.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/merchandising-bundles)*