# CustomerEngagement.ShoppingCart

**Framework**: Proximity Reader  
**Kind**: struct  
**Role**: Structure

A structure that describes the shopping cart content.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+

## Declaration

```swift
struct ShoppingCart
```

## Mentions

- [Adding support for Tap to Share to your app](../adding-support-for-tap-to-share-to-your-app.md)

## Topics

### Structures
- [CustomerEngagement.ShoppingCart.Item](./shoppingcart/item.md)
  An item in a shopping cart, including details like price and quantity.
- [CustomerEngagement.ShoppingCart.Summary](./shoppingcart/summary-swift.struct.md)
  A breakdown of totals, line items, and optional footer text for a shopping cart.
### Initializers
- [init(items: [CustomerEngagement.ShoppingCart.Item], summary: CustomerEngagement.ShoppingCart.Summary)](./shoppingcart/init%28items,summary%29.md)
  Creates a shopping cart summary.
### Instance Properties
- [let items: [CustomerEngagement.ShoppingCart.Item]](./shoppingcart/items.md)
  The items in the shopping cart.
- [let summary: CustomerEngagement.ShoppingCart.Summary](./shoppingcart/summary-swift.property.md)
  A summary section of the shopping cart.

## Relationships

### Conforms To
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Customer screen states, cart data, and cart token
- [CustomerEngagement.Status](./status.md)
  A predefined set of customer engagement screen states.
- [CustomerEngagement.ShoppingCart.Item](./shoppingcart/item.md)
  An item in a shopping cart, including details like price and quantity.
- [CustomerEngagement.ShoppingCart.Summary](./shoppingcart/summary-swift.struct.md)
  A breakdown of totals, line items, and optional footer text for a shopping cart.
- [CustomerEngagement.ShoppingCartToken](./shoppingcarttoken.md)
  A token referencing the shopping cart.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/customerengagement/shoppingcart)*