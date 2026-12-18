# bundleProductID

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The product identifier of the subscription bundle that the next renewal is part of.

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

- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)
- [Merchandising subscription suites in your app](../../../merchandising-suites.md)

## Discussion

[`Product.SubscriptionInfo.RenewalInfo`](../renewalinfo.md) describes the next renewal period, so this value is the bundle that the subscription renews as part of. It’s `nil` when the subscription renews on its own, outside a bundle.

The renewal information continues to describe your app’s subscription in [`currentProductID`](./currentproductid.md) and [`autoRenewPreference`](./autorenewpreference.md), and identifies the bundle separately in this property and [`bundleSubscriptionGroupID`](./bundlesubscriptiongroupid.md).

Compare this value with [`bundleProductID`](../../../transaction/bundleproductid.md) to detect a pending change of bundle tier. A customer’s move to a higher tier takes effect immediately, so both properties report the new bundle. A move to a lower tier takes effect at the next renewal date, and while that change is pending, [`bundleProductID`](../../../transaction/bundleproductid.md) is the bundle the customer has now and this property is the bundle into which the subscription renews.

While the subscription renews as part of a bundle, [`renewalPrice`](./renewalprice.md) is the bundle’s price rather than the price of your app’s subscription. For more information on which price a bundle reports, see [Identify a bundle in transaction information](../../../merchandising-bundles.md#Identify-a-bundle-in-transaction-information).

## See Also

### Identifying a subscription bundle
- [var bundleSubscriptionGroupID: String?](./bundlesubscriptiongroupid.md)
  The subscription group identifier of the subscription bundle that the next renewal is part of.
- [var bundleOriginalTransactionID: String?](./bundleoriginaltransactionid.md)
  The original transaction identifier of the bundle purchase that the next renewal is part of.
- [var willUnbundle: Bool](./willunbundle.md)
  A Boolean value that indicates whether the subscription leaves the bundle at the next renewal and renews as a standalone product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/bundleproductid)*