# CustomerEngagement.Status

**Framework**: Proximity Reader  
**Kind**: enum  
**Role**: Enumeration

A predefined set of customer engagement screen states.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+

## Declaration

```swift
enum Status
```

## Topics

### Getting the status
- [CustomerEngagement.Status.paymentCompleted](./status/paymentcompleted.md)
  A screen indicating a payment is complete.
- [CustomerEngagement.Status.paymentFailed](./status/paymentfailed.md)
  A screen indicating a payment failure.
- [CustomerEngagement.Status.ready](./status/ready.md)
  A screen indicating the session is ready for customer interaction.
### Enumeration Cases
- [CustomerEngagement.Status.checkoutCompleted](./status/checkoutcompleted.md)
  A screen indicating the checkout is complete.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Customer screen states, cart data, and cart token
- [CustomerEngagement.ShoppingCart](./shoppingcart.md)
  A structure that describes the shopping cart content.
- [CustomerEngagement.ShoppingCart.Item](./shoppingcart/item.md)
  An item in a shopping cart, including details like price and quantity.
- [CustomerEngagement.ShoppingCart.Summary](./shoppingcart/summary-swift.struct.md)
  A breakdown of totals, line items, and optional footer text for a shopping cart.
- [CustomerEngagement.ShoppingCartToken](./shoppingcarttoken.md)
  A token referencing the shopping cart.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/customerengagement/status)*