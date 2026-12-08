# renewalQuantity

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The number of seats in a multiseat subscription at its next renewal.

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
let renewalQuantity: Int?
```

## Mentions

- [Managing the life cycle of multiseat subscriptions](../../../managing-the-life-cycle-of-multiseat-subscriptions.md)

## Discussion

The value is the number of seats currently expected at the next renewal, including any seat additions and reductions so far. It can change until the subscription renews.

For more information, see [Managing the life cycle of multiseat subscriptions](../../../managing-the-life-cycle-of-multiseat-subscriptions.md).

## See Also

### Getting multiseat renewal information
- [let multiSeatInfo: Product.SubscriptionInfo.RenewalInfo.MultiSeatInfo?](./multiseatinfo-swift.property.md)
  The seat information for the next renewal of a multiseat subscription.
- [Product.SubscriptionInfo.RenewalInfo.MultiSeatInfo](./multiseatinfo-swift.struct.md)
  The price tiers of a multiseat subscription at its next renewal.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/renewalquantity)*