# price

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The price, in local currency, of the subscription that the bundle contains when a customer purchases it on its own.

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
let price: Decimal
```

## Mentions

- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)

## Discussion

This value is the individual subscription’s own standalone price, which is what a customer pays for that subscription outside the bundle, and not the bundle’s price or a share of it. The bundle’s price is [`price`](../../price.md) on the bundle product.

Because each value in [`bundledSubscriptions`](../bundledsubscriptions.md) carries its own standalone price, you can show what a bundle saves: add up this property across the array and subtract the bundle’s [`price`](../../price.md). Format the result with the bundle’s [`priceFormatStyle`](../../priceformatstyle.md).

For a localized string representation of this price to display to customers, use [`displayPrice`](./displayprice.md) instead.

## See Also

### Getting the price
- [let displayPrice: String](./displayprice.md)
  The localized string representation of [`price`](./price.md), suitable for display.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/bundledsubscription/price)*