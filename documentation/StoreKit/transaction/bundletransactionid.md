# bundleTransactionID

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The transaction identifier of the bundle purchase to which the transaction belongs.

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
var bundleTransactionID: String? { get }
```

## Mentions

- [Merchandising subscription bundles in your app](../merchandising-bundles.md)
- [Merchandising subscription suites in your app](../merchandising-suites.md)
- [Testing a subscription bundle or suite in Xcode](../testing-a-subscription-bundle-or-suite-in-xcode.md)

## Discussion

[`id`](./id.md) uniquely identifies this transaction, which the App Store creates for the auto-renewable subscription your app contributes to the bundle. This property identifies the bundle purchase from which the transaction results. The two values refer to different things: your app’s subscription, and the bundle that contains it. This value is `nil` when the customer purchases the subscription on its own.

Like [`id`](./id.md), this identifier applies to a single billing period, because the App Store creates a new transaction each time the subscription renews. To identify a bundle subscription across its renewals, use [`bundleOriginalTransactionID`](./bundleoriginaltransactionid.md).

This identifier is scoped to a developer account, the same way [`bundleOriginalTransactionID`](./bundleoriginaltransactionid.md) is. Within a billing period, every subscription in the bundle that belongs to the same developer account carries the same value, and subscriptions that belong to a different developer account carry a value of their own. So if you own two of the apps in a bundle, one value groups both of their transactions for the same customer, and you never see the value for an app you don’t own.

For more information on identifying a bundle in transaction information, see [Identify a bundle in transaction information](../merchandising-bundles.md#Identify-a-bundle-in-transaction-information).

## See Also

### Identifying a subscription bundle
- [var bundleProductID: String?](./bundleproductid.md)
  The product identifier of the bundle to which the transaction belongs.
- [var bundleSubscriptionGroupID: String?](./bundlesubscriptiongroupid.md)
  The subscription group identifier of the bundle to which the transaction belongs.
- [var bundleOriginalTransactionID: String?](./bundleoriginaltransactionid.md)
  The original transaction identifier of the bundle purchase to which the transaction belongs.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/bundletransactionid)*