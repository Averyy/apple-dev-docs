# CustomerEngagement

**Framework**: Proximity Reader  
**Kind**: enum  
**Role**: Enumeration

An enumeration of the shared data between the merchant and customer.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+

## Declaration

```swift
enum CustomerEngagement
```

## Overview

This enumeration contains engagement-related structures, such as the shared customer information, customer screen status types, the shopping cart data, and the shopping cart token. Use these types with a [`CustomerEngagementSession`](./customerengagementsession.md) to adopt Tap to Share.

For more information, see [Adding support for Tap to Share to your app](./adding-support-for-tap-to-share-to-your-app.md).

## Topics

### Creating authentication credentials
- [CustomerEngagement.Token](./customerengagement/token.md)
  A token that authenticates access to a customer engagement session.
### Shared customer information structures
- [CustomerEngagement.CustomerInfo](./customerengagement/customerinfo.md)
  A response structure that describes customer information.
- [CustomerEngagement.SignUp](./customerengagement/signup.md)
  Contact information and marketing consent selections a customer provides during a sign-up request.
- [CustomerEngagement.Address](./customerengagement/address.md)
  A customer’s address collected during a customer engagement session.
### Customer screen states, cart data, and cart token
- [CustomerEngagement.Status](./customerengagement/status.md)
  A predefined set of customer engagement screen states.
- [CustomerEngagement.ShoppingCart](./customerengagement/shoppingcart.md)
  A structure that describes the shopping cart content.
- [CustomerEngagement.ShoppingCart.Item](./customerengagement/shoppingcart/item.md)
  An item in a shopping cart, including details like price and quantity.
- [CustomerEngagement.ShoppingCart.Summary](./customerengagement/shoppingcart/summary-swift.struct.md)
  A breakdown of totals, line items, and optional footer text for a shopping cart.
- [CustomerEngagement.ShoppingCartToken](./customerengagement/shoppingcarttoken.md)
  A token referencing the shopping cart.

## See Also

### Customer engagement
- [Customer engagement](./customer-engagement.md)
  Exchange information with customers, such as sign-ups, shopping carts, and payments, with Tap to Share.
- [class CustomerEngagementSession](./customerengagementsession.md)
  The object you create to discover a customer’s device and send requests to the customer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/customerengagement)*