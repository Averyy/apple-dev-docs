# price

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The per-seat price of the seats in this tier.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
let price: Decimal
```

## Discussion

The value is in units of the transaction’s [`currency`](../../currency.md). The App Store Server API and the transaction’s JSON representation give the price in milliunits of the currency.

## See Also

### Getting the price and seats
- [let quantity: Int](./quantity.md)
  The number of seats that the customer bought at this tier’s price.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/multiseatinfo-swift.struct/pricetier/price)*