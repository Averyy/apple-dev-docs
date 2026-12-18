# promotionalOffer(_:compactJWS:)

**Framework**: StoreKit  
**Kind**: method  
**Role**: Type Method

Apply a promotional offer to a purchase.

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
@backDeployed(before: iOS 26.0, macOS 26.0, tvOS 26.0, watchOS 26.0, visionOS 26.0)
static func promotionalOffer(_ offerID: String, compactJWS: String) -> [Product.PurchaseOption]
```

## Mentions

- [Testing a promotional offer in Xcode](../../testing-a-promotional-offer-in-xcode.md)

## Parameters

- `offerID`: The `id` property of the `SubscriptionOffer` to apply.
- `compactJWS`: The JWS signature used to validate a promotional offer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/purchaseoption/promotionaloffer(_:compactjws:))*