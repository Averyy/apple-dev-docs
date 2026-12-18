# isFamilyShareable

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

A Boolean value that indicates whether the subscription that the bundle contains is available for Family Sharing.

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
let isFamilyShareable: Bool
```

## Mentions

- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)

## Discussion

This value reflects the Family Sharing configuration of the individual subscription, not of the bundle. The app that offers the subscription turns on Family Sharing for it in App Store Connect. For more information about Family Sharing, see [Turn-on Family Sharing for in-app purchases](https://developer.apple.com/help/app-store-connect/configure-in-app-purchase-settings/turn-on-family-sharing-for-in-app-purchases).


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/bundledsubscription/isfamilyshareable)*