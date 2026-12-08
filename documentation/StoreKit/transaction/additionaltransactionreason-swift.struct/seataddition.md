# seatAddition

**Framework**: StoreKit  
**Kind**: property  
**Role**: Type Property

A reason that indicates the group purchaser added seats to a multiseat subscription partway through the period.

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
static let seatAddition: Transaction.AdditionalTransactionReason
```

## Mentions

- [Managing the life cycle of multiseat subscriptions](../../managing-the-life-cycle-of-multiseat-subscriptions.md)
- [Testing multiseat subscriptions](../../testing-multiseat-subscriptions.md)

## Discussion

Both the period’s original transaction and the transaction for the added seats have this reason. The raw value is `SEAT_ADDITION`, the same value that the App Store Server API uses.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/additionaltransactionreason-swift.struct/seataddition)*