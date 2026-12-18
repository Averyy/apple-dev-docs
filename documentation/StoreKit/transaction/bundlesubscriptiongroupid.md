# bundleSubscriptionGroupID

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The subscription group identifier of the bundle to which the transaction belongs.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 15.0+
- visionOS 1.0+
- watchOS 8.0+

## Declaration

```swift
@backDeployed(before: iOS 27.0, macOS 27.0, tvOS 27.0, watchOS 27.0, visionOS 27.0)
var bundleSubscriptionGroupID: String? { get }
```

## Mentions

- [Merchandising subscription bundles in your app](../merchandising-bundles.md)
- [Merchandising subscription suites in your app](../merchandising-suites.md)
- [Testing a subscription bundle or suite in Xcode](../testing-a-subscription-bundle-or-suite-in-xcode.md)

## Discussion

Your app keeps its auto-renewable subscriptions in its own subscription group, and a subscription bundle has a subscription group of its own. [`subscriptionGroupID`](./subscriptiongroupid.md) is the group of your app’s subscription, which is what the transaction describes, and this property is the group of the bundle that contains that subscription. This value is `nil` when the customer purchases the subscription on its own.

This is the identifier you pass to [`subscriptionBundle(_:)`](../appstoremerchandisingkind/subscriptionbundle%28_%29.md) to present the bundle sheet with [`presentMerchandising(_:from:)`](../appstore/presentmerchandising%28_,from%29-hkrd.md). That merchandising kind takes the bundle’s subscription group identifier, not its product identifier.

> ❗ **Important**:  Check entitlement and subscription status against your app’s subscription group, not against the bundle’s. Use [`subscriptionGroupID`](./subscriptiongroupid.md) with [`status(for:)`](../product/subscriptioninfo/status%28for%29.md), and read this property only to identify the bundle.

For more information on identifying a bundle in transaction information, see [Identify a bundle in transaction information](../merchandising-bundles.md#Identify-a-bundle-in-transaction-information).

## See Also

### Identifying a subscription bundle
- [var bundleProductID: String?](./bundleproductid.md)
  The product identifier of the bundle to which the transaction belongs.
- [var bundleTransactionID: String?](./bundletransactionid.md)
  The transaction identifier of the bundle purchase to which the transaction belongs.
- [var bundleOriginalTransactionID: String?](./bundleoriginaltransactionid.md)
  The original transaction identifier of the bundle purchase to which the transaction belongs.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/bundlesubscriptiongroupid)*