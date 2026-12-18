# displayName

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The localized display name of the subscription that the bundle contains.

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
let displayName: String
```

## Mentions

- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)

## Discussion

This name describes the individual subscription, not the bundle that contains it. Use it to list what a bundle includes; to display the name of the bundle itself, read [`displayName`](../../displayname.md) on the bundle product.

## See Also

### Identifying the subscription
- [let id: Product.ID](./id.md)
  The unique product identifier of the subscription that the bundle contains.
- [let description: String](./description.md)
  The localized description of the subscription that the bundle contains.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/bundledsubscription/displayname)*