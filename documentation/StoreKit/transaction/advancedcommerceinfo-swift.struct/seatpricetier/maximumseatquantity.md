# maximumSeatQuantity

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The maximum number of seats in this price tier.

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
let maximumSeatQuantity: Int?
```

## Discussion

Each tier covers the seats that follow the previous tier. For example, two tiers with a value of 5 cover seats 1 through 5 and 6 through 10.

This value is `nil` for the last tier, which has no upper bound.

## See Also

### Getting the price and seats
- [let price: Decimal](./price.md)
  The per-seat price of the seats in this tier.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/advancedcommerceinfo-swift.struct/seatpricetier/maximumseatquantity)*