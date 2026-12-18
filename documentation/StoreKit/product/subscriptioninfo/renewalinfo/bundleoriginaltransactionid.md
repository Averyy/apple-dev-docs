# bundleOriginalTransactionID

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The original transaction identifier of the bundle purchase that the next renewal is part of.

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

- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)
- [Merchandising subscription suites in your app](../../../merchandising-suites.md)

## Discussion

[`Product.SubscriptionInfo.RenewalInfo`](../renewalinfo.md) describes the next renewal period, so this value identifies the purchase of the bundle that the subscription renews as part of. It’s `nil` when the subscription renews on its own, outside a bundle.

This identifier belongs to the bundle purchase, as distinct from [`originalTransactionID`](./originaltransactionid.md), and from [`currentProductID`](./currentproductid.md) and [`autoRenewPreference`](./autorenewpreference.md), which describe your app’s subscription. Like other original transaction identifiers, it remains the same across the bundle’s renewals, so you can use it to correlate the renewal with the bundle purchase, and with the bundle that the transaction for the current period reports in [`bundleOriginalTransactionID`](../../../transaction/bundleoriginaltransactionid.md).

For more information on identifying a bundle in transaction information, see [Identify a bundle in transaction information](../../../merchandising-bundles.md#Identify-a-bundle-in-transaction-information).

## See Also

### Identifying a subscription bundle
- [var bundleProductID: String?](./bundleproductid.md)
  The product identifier of the subscription bundle that the next renewal is part of.
- [var bundleSubscriptionGroupID: String?](./bundlesubscriptiongroupid.md)
  The subscription group identifier of the subscription bundle that the next renewal is part of.
- [var willUnbundle: Bool](./willunbundle.md)
  A Boolean value that indicates whether the subscription leaves the bundle at the next renewal and renews as a standalone product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/bundleoriginaltransactionid)*