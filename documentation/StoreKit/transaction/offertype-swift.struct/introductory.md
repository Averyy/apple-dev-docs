# introductory

**Framework**: StoreKit  
**Kind**: property  
**Role**: Type Property

An introductory offer for an auto-renewable subscription.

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
static let introductory: Transaction.OfferType
```

## Mentions

- [Testing an introductory offer in Xcode](../../testing-an-introductory-offer-in-xcode.md)

## Discussion

For more information about introductory offers, see [Set up introductory offers for auto-renewable subscriptions](https://developer.apple.com/help/app-store-connect/manage-subscriptions/set-up-introductory-offers-for-auto-renewable-subscriptions).

The raw value of the [`introductory`](./introductory.md) offer type is `1`.

## See Also

### Getting offer types
- [static let promotional: Transaction.OfferType](./promotional.md)
  A promotional offer for an auto-renewable subscription.
- [static let code: Transaction.OfferType](./code.md)
  An offer code.
- [static var winBack: Transaction.OfferType](./winback.md)
  A win-back offer for an auto-renewable subscription.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/offertype-swift.struct/introductory)*