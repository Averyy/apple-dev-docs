# subscriptionGroupDisplayName

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The localized display name of the subscription group to which the bundled subscription belongs.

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
let subscriptionGroupDisplayName: String
```

## Mentions

- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)

## Discussion

This name describes the individual subscription’s own group, in the app that offers that subscription. To display the name of the bundle’s group instead, read [`groupDisplayName`](../groupdisplayname.md) on the bundle product.

## See Also

### Identifying the subscription group
- [let subscriptionGroupID: String](./subscriptiongroupid.md)
  The subscription group identifier of the subscription that the bundle contains.
- [let subscriptionGroupLevel: Int](./subscriptiongrouplevel.md)
  The level of the subscription that the bundle contains within its own app’s subscription group.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/bundledsubscription/subscriptiongroupdisplayname)*