# description

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The localized description of the subscription that the bundle contains.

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
let description: String
```

## Mentions

- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)

## Discussion

This value describes the individual subscription, not the bundle that contains it. To display the description of the bundle itself, read [`description`](../../description.md) on the bundle product.

## See Also

### Identifying the subscription
- [let id: Product.ID](./id.md)
  The unique product identifier of the subscription that the bundle contains.
- [let displayName: String](./displayname.md)
  The localized display name of the subscription that the bundle contains.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/bundledsubscription/description)*