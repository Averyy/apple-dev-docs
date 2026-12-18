# bundledSubscriptions

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The auto-renewable subscriptions that a subscription bundle contains.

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
let bundledSubscriptions: [Product.SubscriptionInfo.BundledSubscription]
```

## Mentions

- [Merchandising subscription bundles in your app](../../merchandising-bundles.md)
- [Testing a subscription bundle or suite in Xcode](../../testing-a-subscription-bundle-or-suite-in-xcode.md)

## Discussion

This array contains a [`Product.SubscriptionInfo.BundledSubscription`](./bundledsubscription.md) for each subscription in a bundle product, which is a product whose [`type`](../type.md) is [`subscriptionBundle`](../producttype/subscriptionbundle.md). The array is empty for every other product type.

Read this array instead of requesting each subscription in the bundle separately with [`products(for:)`](../products%28for%29.md). It provides each subscription’s product identifier, localized name and description, standalone price, and subscription group from the bundle product you already have.

To show how much a customer saves by subscribing to the bundle, add up [`price`](./bundledsubscription/price.md) across the array and subtract the bundle’s [`price`](../price.md). Format the result with the bundle’s [`priceFormatStyle`](../priceformatstyle.md).

For more information about merchandising a bundle in your app, see [Merchandising subscription bundles in your app](../../merchandising-bundles.md).

## See Also

### Getting the subscriptions in a bundle
- [Product.SubscriptionInfo.BundledSubscription](./bundledsubscription.md)
  Information about an individual auto-renewable subscription that a subscription bundle contains.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/bundledsubscriptions)*