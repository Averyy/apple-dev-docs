# Testing a subscription bundle or suite in Xcode

**Framework**: StoreKit  
**Role**: Article

Verify that your app identifies a locally configured subscription bundle or suite, and delivers its leaf subscription.

## Overview

A subscription bundle and a subscription suite each group auto-renewable subscriptions into a single product. StoreKit Testing in Xcode lets you create either one locally in your StoreKit configuration file, so you can develop and test against it before Apple configures one for your apps.

This testing scenario uses the following terms:

- **Subscription bundle**: A single purchasable product, of type [`subscriptionBundle`](./product/producttype/subscriptionbundle.md), that groups auto-renewable subscriptions from one or more apps. The bundle has its own product identifier, its own subscription group, and its own price, which is lower than the total of the individual subscriptions. A customer can also buy each of a bundle’s subscriptions on its own.
- **Subscription suite**: A single purchasable product, of type [`subscriptionSuite`](./product/producttype/subscriptionsuite.md), that entitles a customer to your service in each of the apps the suite spans. The suite is the only purchasable product: the subscriptions it contains exist only to deliver the service, and a customer can’t buy them individually. That’s what distinguishes a suite from a bundle, and it means a customer can’t upgrade into a suite from an individual subscription, or leave a suite and keep one.
- **Leaf subscription**: The individual auto-renewable subscription inside a bundle or a suite that your app delivers its service for. Your app reads its product identifier from the transaction. All of a bundle’s or a suite’s subscriptions share the same duration as the bundle or suite itself.

To configure a subscription bundle or a subscription suite for local testing, use a StoreKit configuration file in Xcode 27 or later, and build your app with the iOS & iPadOS 27 SDK or later. To test merchandising and purchasing a bundle or suite, run your app on a physical or simulated device with iOS 27 or later, or the corresponding release on another platform. For the availability of each property your app reads, see its reference page.

### Set up the test

Before you start, complete the basic setup in [Testing Apple In-App Purchases with StoreKit Testing in Xcode](./testing-in-app-purchases-with-storekit-testing-in-xcode.md).

Additional setup steps for this test scenario are:

- Configure a subscription bundle or a subscription suite in your StoreKit configuration file, along with the auto-renewable subscription your app contributes to it.
- In your app, wrap the code that matches [`type`](./product/type.md) against [`subscriptionBundle`](./product/producttype/subscriptionbundle.md) or [`subscriptionSuite`](./product/producttype/subscriptionsuite.md) in an availability check, and do the same for the code that reads [`bundledSubscriptions`](./product/subscriptioninfo/bundledsubscriptions.md).
- In your app, start tasks that iterate [`updates`](./transaction/updates.md) and [`updates`](./product/subscriptioninfo/status-swift.struct/updates.md) as soon as your app launches.

### Test a subscription bundle or a subscription suite

To test a subscription bundle or a subscription suite, run your app in the Xcode environment and follow these steps:

1. In your app, request the product with [`products(for:)`](./product/products%28for%29.md), passing the bundle or suite identifier along with the identifiers of the subscriptions your app sells on its own.
2. In your code, verify that [`type`](./product/type.md) is [`subscriptionBundle`](./product/producttype/subscriptionbundle.md) for a bundle, or [`subscriptionSuite`](./product/producttype/subscriptionsuite.md) for a suite, and that [`subscription`](./product/subscription.md) isn’t `nil`.
3. For a bundle, verify that [`bundledSubscriptions`](./product/subscriptioninfo/bundledsubscriptions.md) contains a [`Product.SubscriptionInfo.BundledSubscription`](./product/subscriptioninfo/bundledsubscription.md) for each subscription you configured. For a suite, verify that the array is empty, because a suite doesn’t report the subscriptions it contains.
4. In your app, buy the bundle or suite product with [`purchase(options:)`](./product/purchase%28options%29.md).
5. In your code, verify that the transaction the purchase returns describes your app’s leaf subscription: [`productID`](./transaction/productid.md) and [`subscriptionGroupID`](./transaction/subscriptiongroupid.md) are the leaf subscription’s identifiers, and [`bundleProductID`](./transaction/bundleproductid.md), [`bundleSubscriptionGroupID`](./transaction/bundlesubscriptiongroupid.md), [`bundleTransactionID`](./transaction/bundletransactionid.md), and [`bundleOriginalTransactionID`](./transaction/bundleoriginaltransactionid.md) identify the bundle or suite.
6. Check that your app delivers the content for [`productID`](./transaction/productid.md), and then calls [`finish()`](./transaction/finish%28%29.md).
7. In your code, iterate [`currentEntitlements`](./transaction/currententitlements.md) and verify that it entitles the customer to the leaf subscription, and that [`bundleProductID`](./transaction/bundleproductid.md) on that transaction identifies the bundle or suite. Don’t gate access on an entitlement or status query for the bundle or suite product itself.

### Test upgrading from an individual subscription to a bundle

To test a customer upgrading from an individual subscription to a bundle, follow these steps:

1. In Xcode, choose Debug > StoreKit > Manage Transactions, select the transaction from the bundle purchase, and click Delete. The customer returns to an unsubscribed state.
2. In your app, buy the leaf subscription on its own.
3. In your app, buy the bundle that contains that subscription.
4. In your code, verify that [`updates`](./transaction/updates.md) delivers a revoked transaction with a [`revocationReason`](./transaction/revocationreason-swift.property.md) of [`upgradedToBundle`](./transaction/revocationreason-swift.struct/upgradedtobundle.md), and that the customer stays entitled throughout.
5. In your code, verify that [`status(for:)`](./product/subscriptioninfo/status%28for%29.md) returns two statuses for the group, one [`revoked`](./product/subscriptioninfo/renewalstate/revoked.md) and one [`subscribed`](./product/subscriptioninfo/renewalstate/subscribed.md).

> ❗ **Important**:  The [`price`](./transaction/price.md) is the price of the bundle or suite, not the price of your app’s subscription on its own, and every leaf subscription reports that same full price. Don’t sum [`price`](./transaction/price.md) across your apps to calculate revenue, and don’t treat a revocation as churn.

Customers leave a bundle in the subscription settings for their Apple Account, and keep the individual subscription. When a customer does, [`willUnbundle`](./product/subscriptioninfo/renewalinfo/willunbundle.md) is `true`, and [`expirationReason`](./product/subscriptioninfo/renewalinfo/expirationreason-swift.property.md) is [`unbundled`](./product/subscriptioninfo/renewalinfo/expirationreason-swift.struct/unbundled.md) after the change takes effect at the next renewal date. The [`willUnbundle`](./product/subscriptioninfo/renewalinfo/willunbundle.md) property is the only signal that distinguishes leaving a bundle from an ordinary cancellation, because [`willAutoRenew`](./product/subscriptioninfo/renewalinfo/willautorenew.md) is `false` in both cases. A suite doesn’t have an equivalent, because a customer can’t keep one of its subscriptions on its own — canceling a suite ends the service in every app the suite spans.

[`SKTestSession`](../StoreKitTest/sktestsession.md) has no bundle-specific or suite-specific API, so run this scenario by hand rather than from an automated test suite.

Your app can also merchandise a bundle with the App Store’s bundle sheet by calling [`presentMerchandising(_:from:)`](./appstore/presentmerchandising%28_,from%29-hkrd.md), or [`presentMerchandising(_:from:)`](./appstore/presentmerchandising%28_,from%29-8bblo.md) in macOS, and passing [`subscriptionBundle(_:)`](./appstoremerchandisingkind/subscriptionbundle%28_%29.md) with the bundle’s subscription group identifier. The sheet merchandises bundles only, and it isn’t available in visionOS or watchOS.

### Reset or rerun the test

To run these tests again, delete the transactions. In Xcode, choose Debug > StoreKit > Manage Transactions, select the transactions, and click Delete.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/testing-a-subscription-bundle-or-suite-in-xcode)*