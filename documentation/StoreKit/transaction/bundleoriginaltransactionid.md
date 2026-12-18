# bundleOriginalTransactionID

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The original transaction identifier of the bundle purchase to which the transaction belongs.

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
var bundleOriginalTransactionID: String? { get }
```

## Mentions

- [Merchandising subscription bundles in your app](../merchandising-bundles.md)
- [Merchandising subscription suites in your app](../merchandising-suites.md)
- [Testing a subscription bundle or suite in Xcode](../testing-a-subscription-bundle-or-suite-in-xcode.md)

## Discussion

[`originalID`](./originalid.md) is the original transaction identifier of your app’s subscription, which is what the transaction describes, and this property is the original transaction identifier of the bundle that contains that subscription. This value is the one to group a bundle subscription’s transactions on, in the same way you group your app’s subscription on [`originalID`](./originalid.md), because it stays the same across the bundle’s renewals. This value is `nil` when the customer purchases the subscription on its own.

### Understand the scope of the identifier

This identifier is scoped to a developer account. Every subscription in the bundle that belongs to the same developer account shares one value, and subscriptions that belong to a different developer account have a value of their own.

Consider a bundle that contains three subscriptions, A, B, and C, where A and B belong to one developer account and C belongs to another. The transactions for A and B carry the same `bundleOriginalTransactionID`, and the transaction for C carries a different one. If you own the apps that contribute A and B, a single value groups both of their transactions for the same customer, and you never see C’s value.

The same scoping applies to a subscription suite.

*Developer account* here means an account in the App Store, which is the boundary the App Store uses to scope this value. It doesn’t correspond to any organizational structure outside the App Store.

> ❗ **Important**:  A bundle plan change starts a new original transaction identifier. The bundle subscription has a different original transaction identifier from the standalone subscription it replaces when the customer upgrades into a bundle, and from the standalone subscription that resumes after the customer unbundles. If your server keys subscriber records on the original transaction identifier, follow `previousOriginalTransactionId` in [`JWSTransactionDecodedPayload`](../../AppStoreServerAPI/jwstransactiondecodedpayload.md) to link those records across the change.

For more information on identifying a bundle in transaction information, see [Identify a bundle in transaction information](../merchandising-bundles.md#Identify-a-bundle-in-transaction-information).

## See Also

### Identifying a subscription bundle
- [var bundleProductID: String?](./bundleproductid.md)
  The product identifier of the bundle to which the transaction belongs.
- [var bundleSubscriptionGroupID: String?](./bundlesubscriptiongroupid.md)
  The subscription group identifier of the bundle to which the transaction belongs.
- [var bundleTransactionID: String?](./bundletransactionid.md)
  The transaction identifier of the bundle purchase to which the transaction belongs.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/bundleoriginaltransactionid)*