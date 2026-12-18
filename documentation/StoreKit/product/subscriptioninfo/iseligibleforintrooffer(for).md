# isEligibleForIntroOffer(for:)

**Framework**: StoreKit  
**Kind**: method  
**Role**: Type Method

Returns a Boolean value that determines the customer’s eligibility for an introductory offer within the provided subscription group.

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
static func isEligibleForIntroOffer(for groupID: String) async -> Bool
```

## Mentions

- [Testing an introductory offer in Xcode](../../testing-an-introductory-offer-in-xcode.md)

## Return Value

`true` if the customer is eligible for an introductory offer on any auto-renewable subscription within the subscription group; `false` otherwise.

## Discussion

This value may be `true` even if you haven’t set up an introductory offer in App Store Connect.

## Parameters

- `groupID`: The subscription group identifier to check eligibility for an introductory offer.

## See Also

### Getting introductory offer details
- [var isEligibleForIntroOffer: Bool](./iseligibleforintrooffer.md)
  A Boolean value that indicates whether the customer is eligible for an introductory offer.
- [let introductoryOffer: Product.SubscriptionOffer?](./introductoryoffer.md)
  Information about the introductory offer available for the auto-renewable subscription.
- [Product.SubscriptionOffer](../subscriptionoffer.md)
  Information about a subscription offer that you configure in App Store Connect.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/iseligibleforintrooffer(for:))*