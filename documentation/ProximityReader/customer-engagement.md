# Customer engagement

**Framework**: Proximity Reader  
**Role**: API Collection

Exchange information with customers, such as sign-ups, shopping carts, and payments, with Tap to Share.

## Overview

Create a [`CustomerEngagementSession`](./customerengagementsession.md) and call [`open(using:)`](./customerengagementsession/open%28using%29.md) to discover a customer’s device. Use the session to request customer information, update the customer’s screen and shopping cart, and request payment. The types in [`CustomerEngagement`](./customerengagement.md) describe the information you exchange.

## Topics

### Essentials
- [Adding support for Tap to Share to your app](./adding-support-for-tap-to-share-to-your-app.md)
  Request and share customer information on device.
### Running an engagement
- [class CustomerEngagementSession](./customerengagementsession.md)
  The object you create to discover a customer’s device and send requests to the customer.
- [enum CustomerEngagement](./customerengagement.md)
  An enumeration of the shared data between the merchant and customer.
- [CustomerEngagement.Token](./customerengagement/token.md)
  A token that authenticates access to a customer engagement session.
### Collecting customer information
- [CustomerEngagement.CustomerInfo](./customerengagement/customerinfo.md)
  A response structure that describes customer information.
- [CustomerEngagement.SignUp](./customerengagement/signup.md)
  Contact information and marketing consent selections a customer provides during a sign-up request.
- [CustomerEngagement.Address](./customerengagement/address.md)
  A customer’s address collected during a customer engagement session.
- [CustomerEngagementSession.ConsentOption](./customerengagementsession/consentoption.md)
  An option on the sign-up form to receive promotional emails and text messages.
### Sharing a shopping cart and screen status
- [CustomerEngagement.ShoppingCart](./customerengagement/shoppingcart.md)
  A structure that describes the shopping cart content.
- [CustomerEngagement.ShoppingCartToken](./customerengagement/shoppingcarttoken.md)
  A token referencing the shopping cart.
- [CustomerEngagement.Status](./customerengagement/status.md)
  A predefined set of customer engagement screen states.

## See Also

### Customer engagement
- [class CustomerEngagementSession](./customerengagementsession.md)
  The object you create to discover a customer’s device and send requests to the customer.
- [enum CustomerEngagement](./customerengagement.md)
  An enumeration of the shared data between the merchant and customer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/customer-engagement)*