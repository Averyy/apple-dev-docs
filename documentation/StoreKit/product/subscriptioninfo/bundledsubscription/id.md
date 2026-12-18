# id

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The unique product identifier of the subscription that the bundle contains.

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
let id: Product.ID
```

## Mentions

- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)

## Discussion

This value identifies the individual subscription, not the bundle that contains it. It’s the same product identifier your app uses to entitle the customer, and the same value that [`productID`](../../../transaction/productid.md) contains for a bundle purchase. To identify the bundle itself, read [`id`](../../id.md) on the bundle product, or [`bundleProductID`](../../../transaction/bundleproductid.md) on the transaction.

## See Also

### Identifying the subscription
- [let displayName: String](./displayname.md)
  The localized display name of the subscription that the bundle contains.
- [let description: String](./description.md)
  The localized description of the subscription that the bundle contains.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/bundledsubscription/id)*