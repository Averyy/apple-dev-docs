# subscriptionGroupLevel

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The level of the subscription that the bundle contains within its own app’s subscription group.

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
let subscriptionGroupLevel: Int
```

## Mentions

- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)

## Discussion

This value is the rank that the app offering the subscription assigns to it in App Store Connect, relative to the other subscriptions in that same group. Subscriptions with the highest level of service in a group have a level of `1`, and subscriptions with lower levels of service have levels of `2` or greater. For more information about these levels, see [`groupLevel`](../grouplevel.md).

> ❗ **Important**:  This level describes the subscription’s position in its own app’s subscription group. It doesn’t rank the subscriptions within the bundle, and it doesn’t describe the bundle’s position in the bundle’s own subscription group.

## See Also

### Identifying the subscription group
- [let subscriptionGroupID: String](./subscriptiongroupid.md)
  The subscription group identifier of the subscription that the bundle contains.
- [let subscriptionGroupDisplayName: String](./subscriptiongroupdisplayname.md)
  The localized display name of the subscription group to which the bundled subscription belongs.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/bundledsubscription/subscriptiongrouplevel)*