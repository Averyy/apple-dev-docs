# updateStatus(_:)

**Framework**: Proximity Reader  
**Kind**: method  
**Role**: Instance Method

Updates the status on the customer’s screen.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+

## Declaration

```swift
final func updateStatus(_ status: CustomerEngagement.Status) async throws
```

## Mentions

- [Adding support for Tap to Share to your app](../adding-support-for-tap-to-share-to-your-app.md)

## Discussion

When there isn’t any form, like a sign-up form being displayed, the screen defaults to [`CustomerEngagement.Status.ready`](../customerengagement/status/ready.md) unless there is a [`CustomerEngagement.ShoppingCart`](../customerengagement/shoppingcart.md). [`CustomerEngagement.Status.ready`](../customerengagement/status/ready.md) resets the default screen from [`CustomerEngagement.ShoppingCart`](../customerengagement/shoppingcart.md).

> **Throws**: [`CustomerEngagementSession.Error`](./error.md) if the request fails.

## Parameters

- `status`: An enum that defines a fixed status text which includes a title and a subtitle.

## See Also

### Updating the customer status and cart
- [func updateShoppingCart(CustomerEngagement.ShoppingCart) async throws -> CustomerEngagement.ShoppingCartToken](./updateshoppingcart%28_%29.md)
  Updates the shopping cart on the customer’s device.
- [CustomerEngagement.Status](../customerengagement/status.md)
  A predefined set of customer engagement screen states.
- [CustomerEngagement.ShoppingCart](../customerengagement/shoppingcart.md)
  A structure that describes the shopping cart content.
- [CustomerEngagement.ShoppingCartToken](../customerengagement/shoppingcarttoken.md)
  A token referencing the shopping cart.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/customerengagementsession/updatestatus(_:))*