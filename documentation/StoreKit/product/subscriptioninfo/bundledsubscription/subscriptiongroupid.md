# subscriptionGroupID

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The subscription group identifier of the subscription that the bundle contains.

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
let subscriptionGroupID: String
```

## Mentions

- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)

## Discussion

This identifier belongs to the individual subscription’s own group, in the app that offers that subscription. It isn’t the bundle’s group: a bundle has a subscription group of its own, which you read from [`subscriptionGroupID`](../subscriptiongroupid.md) on the bundle product and pass to [`subscriptionBundle(_:)`](../../../appstoremerchandisingkind/subscriptionbundle%28_%29.md) to merchandise the bundle.

For a subscription that your app offers, this value matches the [`subscriptionGroupID`](../../../transaction/subscriptiongroupid.md) of the transaction a bundle purchase creates.

## See Also

### Identifying the subscription group
- [let subscriptionGroupDisplayName: String](./subscriptiongroupdisplayname.md)
  The localized display name of the subscription group to which the bundled subscription belongs.
- [let subscriptionGroupLevel: Int](./subscriptiongrouplevel.md)
  The level of the subscription that the bundle contains within its own app’s subscription group.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/bundledsubscription/subscriptiongroupid)*