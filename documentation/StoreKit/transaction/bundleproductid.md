# bundleProductID

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The product identifier of the bundle to which the transaction belongs.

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
var bundleProductID: String? { get }
```

## Mentions

- [Merchandising subscription bundles in your app](../merchandising-bundles.md)
- [Merchandising subscription suites in your app](../merchandising-suites.md)
- [Testing a subscription bundle or suite in Xcode](../testing-a-subscription-bundle-or-suite-in-xcode.md)

## Discussion

A subscription bundle purchase creates a transaction for the auto-renewable subscription that your app contributes to the bundle, not for the bundle product. [`productID`](./productid.md) is that subscription’s product identifier, and this property is the product identifier of the bundle that contains it. This value is `nil` when the customer purchases the subscription on its own.

Pass this identifier to [`products(for:)`](../product/products%28for%29.md) to request the bundle itself as a [`Product`](../product.md), and read its localized name, its price, and the subscriptions it contains in [`bundledSubscriptions`](../product/subscriptioninfo/bundledsubscriptions.md).

> **Note**:  Entitle the customer with [`productID`](./productid.md), which is the same whether the customer purchases the subscription on its own or as part of a bundle. Read this property when your app needs to know that a bundle is the source of that entitlement.

For more information on identifying a bundle in transaction information, see [Identify a bundle in transaction information](../merchandising-bundles.md#Identify-a-bundle-in-transaction-information).

## See Also

### Identifying a subscription bundle
- [var bundleSubscriptionGroupID: String?](./bundlesubscriptiongroupid.md)
  The subscription group identifier of the bundle to which the transaction belongs.
- [var bundleTransactionID: String?](./bundletransactionid.md)
  The transaction identifier of the bundle purchase to which the transaction belongs.
- [var bundleOriginalTransactionID: String?](./bundleoriginaltransactionid.md)
  The original transaction identifier of the bundle purchase to which the transaction belongs.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/bundleproductid)*