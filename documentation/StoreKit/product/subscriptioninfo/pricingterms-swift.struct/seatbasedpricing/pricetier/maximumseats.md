# maximumSeats

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The upper limit of this tier’s seat range.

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
let maximumSeats: Int?
```

## Discussion

The range includes this number of seats. This value is `nil` for the last tier, which applies to every seat count from [`minimumSeats`](./minimumseats.md) up.

## See Also

### Getting the seat range
- [let minimumSeats: Int](./minimumseats.md)
  The seat count at which this tier’s range starts.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/seatbasedpricing/pricetier/maximumseats)*