# Product.SubscriptionInfo.RenewalInfo.MultiSeatInfo

**Framework**: StoreKit  
**Kind**: struct  
**Role**: Structure

The price tiers of a multiseat subscription at its next renewal.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
struct MultiSeatInfo
```

## Topics

### Getting the renewal price tiers
- [let renewalPriceTiers: [Transaction.MultiSeatInfo.PriceTier]](./multiseatinfo-swift.struct/renewalpricetiers.md)
  The price tiers of the seats at the next renewal, with the number of seats at each price.

## Relationships

### Conforms To
- [Equatable](../../../../Swift/equatable.md)
- [Hashable](../../../../Swift/hashable.md)
- [Sendable](../../../../Swift/sendable.md)
- [SendableMetatype](../../../../Swift/sendablemetatype.md)

## See Also

### Getting multiseat renewal information
- [let renewalQuantity: Int?](./renewalquantity.md)
  The number of seats in a multiseat subscription at its next renewal.
- [let multiSeatInfo: Product.SubscriptionInfo.RenewalInfo.MultiSeatInfo?](./multiseatinfo-swift.property.md)
  The seat information for the next renewal of a multiseat subscription.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/multiseatinfo-swift.struct)*