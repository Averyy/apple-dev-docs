# willUnbundle

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

A Boolean value that indicates whether the subscription leaves the bundle at the next renewal and renews as a standalone product.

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
var willUnbundle: Bool { get }
```

## Mentions

- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)
- [Testing a subscription bundle or suite in Xcode](../../../testing-a-subscription-bundle-or-suite-in-xcode.md)
- [Merchandising subscription suites in your app](../../../merchandising-suites.md)

## Discussion

[`Product.SubscriptionInfo.RenewalInfo`](../renewalinfo.md) describes the next renewal period, so this value tells you what happens to the bundle at the next renewal date, while [`currentProductID`](./currentproductid.md) and [`autoRenewPreference`](./autorenewpreference.md) describe your app’s subscription. The value is `false` when the subscription isn’t part of a bundle, in which case [`bundleProductID`](./bundleproductid.md) is `nil`.

> **Note**:  This property applies to subscription bundles only. A subscription suite has no standalone counterpart, so there’s nothing for the subscription to fall back to, and this property is always `false` for a product in a suite. It’s never absent — the value is a Boolean, so read `false` rather than checking for a missing value.

When the value is `true`, the subscription leaves the bundle at the next renewal date and renews as a standalone product at its standalone price. The customer keeps access to your content across that change, so treat the transition as a continuing subscription rather than a lapse. While the subscription renews as part of the bundle, [`renewalPrice`](./renewalprice.md) is the bundle’s price.

This property is the only signal that distinguishes unbundling from an ordinary cancellation. In both cases the bundle stops auto-renewing and [`willAutoRenew`](./willautorenew.md) is `false` for the bundle; only unbundling sets this property to `true`. When the bundle expires for this reason, [`expirationReason`](./expirationreason-swift.property.md) is [`unbundled`](./expirationreason-swift.struct/unbundled.md).

Customers unbundle in the subscription settings for their Apple Account. For more information on detecting when a subscription leaves a bundle, see [Detect when a subscription leaves a bundle](../../../merchandising-bundles.md#Detect-when-a-subscription-leaves-a-bundle).

## See Also

### Identifying a subscription bundle
- [var bundleProductID: String?](./bundleproductid.md)
  The product identifier of the subscription bundle that the next renewal is part of.
- [var bundleSubscriptionGroupID: String?](./bundlesubscriptiongroupid.md)
  The subscription group identifier of the subscription bundle that the next renewal is part of.
- [var bundleOriginalTransactionID: String?](./bundleoriginaltransactionid.md)
  The original transaction identifier of the bundle purchase that the next renewal is part of.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/willunbundle)*