# Product.SubscriptionInfo.BundledSubscription

**Framework**: StoreKit  
**Kind**: struct  
**Role**: Structure

Information about an individual auto-renewable subscription that a subscription bundle contains.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
struct BundledSubscription
```

## Mentions

- [Merchandising subscription bundles in your app](../../merchandising-bundles.md)
- [Testing a subscription bundle or suite in Xcode](../../testing-a-subscription-bundle-or-suite-in-xcode.md)

## Discussion

The [`bundledSubscriptions`](./bundledsubscriptions.md) array contains one value of this type for each subscription in a bundle product. Each value describes that subscription — its product identifier, localized name and description, standalone price, Family Sharing eligibility, and subscription group — and not the bundle that contains it. The bundle’s own metadata comes from the [`Product`](../../product.md) you request for the bundle.

This type doesn’t include the subscription’s duration or product type. All of the subscriptions in a bundle share the bundle’s duration, which you read from [`subscriptionPeriod`](./subscriptionperiod.md) on the bundle product. If you need an individual subscription’s duration or product type, request it as a [`Product`](../../product.md) of its own with [`products(for:)`](../products%28for%29.md), then read [`subscription`](../subscription.md) and [`type`](../type.md).

For more information about merchandising a bundle in your app, see [Merchandising subscription bundles in your app](../../merchandising-bundles.md).

## Topics

### Identifying the subscription
- [let id: Product.ID](./bundledsubscription/id.md)
  The unique product identifier of the subscription that the bundle contains.
- [let displayName: String](./bundledsubscription/displayname.md)
  The localized display name of the subscription that the bundle contains.
- [let description: String](./bundledsubscription/description.md)
  The localized description of the subscription that the bundle contains.
### Getting the price
- [let price: Decimal](./bundledsubscription/price.md)
  The price, in local currency, of the subscription that the bundle contains when a customer purchases it on its own.
- [let displayPrice: String](./bundledsubscription/displayprice.md)
  The localized string representation of [`price`](./bundledsubscription/price.md), suitable for display.
### Identifying the subscription group
- [let subscriptionGroupID: String](./bundledsubscription/subscriptiongroupid.md)
  The subscription group identifier of the subscription that the bundle contains.
- [let subscriptionGroupDisplayName: String](./bundledsubscription/subscriptiongroupdisplayname.md)
  The localized display name of the subscription group to which the bundled subscription belongs.
- [let subscriptionGroupLevel: Int](./bundledsubscription/subscriptiongrouplevel.md)
  The level of the subscription that the bundle contains within its own app’s subscription group.
### Determining Family Sharing eligibility
- [let isFamilyShareable: Bool](./bundledsubscription/isfamilyshareable.md)
  A Boolean value that indicates whether the subscription that the bundle contains is available for Family Sharing.

## Relationships

### Conforms To
- [Equatable](../../../Swift/equatable.md)
- [Hashable](../../../Swift/hashable.md)
- [Sendable](../../../Swift/sendable.md)
- [SendableMetatype](../../../Swift/sendablemetatype.md)

## See Also

### Getting the subscriptions in a bundle
- [let bundledSubscriptions: [Product.SubscriptionInfo.BundledSubscription]](./bundledsubscriptions.md)
  The auto-renewable subscriptions that a subscription bundle contains.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/bundledsubscription)*