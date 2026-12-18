# displayPrice

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The localized string representation of [`price`](./price.md), suitable for display.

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
let displayPrice: String
```

## Mentions

- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)

## Discussion

This string is the individual subscription’s own standalone price, formatted for the storefront to which the customer’s device connects. It isn’t the bundle’s price; to display that, read [`displayPrice`](../../displayprice.md) on the bundle product.

To perform arithmetic with the price, for example, to total the standalone prices in [`bundledSubscriptions`](../bundledsubscriptions.md) and compare them to the bundle’s [`price`](../../price.md), use [`price`](./price.md) and format the result with the bundle’s [`priceFormatStyle`](../../priceformatstyle.md).

## See Also

### Getting the price
- [let price: Decimal](./price.md)
  The price, in local currency, of the subscription that the bundle contains when a customer purchases it on its own.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/bundledsubscription/displayprice)*