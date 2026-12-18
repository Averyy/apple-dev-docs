# bundleSubscriptionGroupID

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The subscription group identifier of the subscription bundle that the next renewal is part of.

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

- [Merchandising subscription suites in your app](../../../merchandising-suites.md)
- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)

## Discussion

[`Product.SubscriptionInfo.RenewalInfo`](../renewalinfo.md) describes the next renewal period, so this value is the subscription group of the bundle that the subscription renews as part of. It’s `nil` when the subscription renews on its own, outside a bundle.

This identifier belongs to the bundle, not to your app’s subscription. [`currentProductID`](./currentproductid.md) and [`autoRenewPreference`](./autorenewpreference.md) describe your app’s subscription, and [`subscriptionGroupID`](../subscriptiongroupid.md) is the group that subscription belongs to; this property and [`bundleProductID`](./bundleproductid.md) identify the bundle. The same identifier appears on the transaction for the current period as [`bundleSubscriptionGroupID`](../../../transaction/bundlesubscriptiongroupid.md).

Pass this value to [`subscriptionBundle(_:)`](../../../appstoremerchandisingkind/subscriptionbundle%28_%29.md) to present the bundle sheet for the customer’s bundle. For more information on presenting the bundle sheet, see [Present the bundle sheet to merchandise bundles](../../../merchandising-bundles.md#Present-the-bundle-sheet-to-merchandise-bundles).

> ❗ **Important**:  [`subscriptionBundle(_:)`](../../../appstoremerchandisingkind/subscriptionbundle%28_%29.md) takes a bundle’s subscription group identifier, not its product identifier.

## See Also

### Identifying a subscription bundle
- [var bundleProductID: String?](./bundleproductid.md)
  The product identifier of the subscription bundle that the next renewal is part of.
- [var bundleOriginalTransactionID: String?](./bundleoriginaltransactionid.md)
  The original transaction identifier of the bundle purchase that the next renewal is part of.
- [var willUnbundle: Bool](./willunbundle.md)
  A Boolean value that indicates whether the subscription leaves the bundle at the next renewal and renews as a standalone product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/bundlesubscriptiongroupid)*