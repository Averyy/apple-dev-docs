# CustomerEngagementSession

**Framework**: Proximity Reader  
**Kind**: class  
**Role**: Class

The object you create to discover a customer’s device and send requests to the customer.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+

## Declaration

```swift
final class CustomerEngagementSession
```

## Mentions

- [Adding support for Tap to Share to your app](./adding-support-for-tap-to-share-to-your-app.md)

## Overview

Use a `CustomerEngagementSession` object to manage your session with the customer’s device. Start your engagement by calling [`open(using:)`](./customerengagementsession/open%28using%29.md), which returns when the devices are brought together. Call [`close()`](./customerengagementsession/close%28%29.md) to end your session with the customer.

## Topics

### Adopting Tap to Share
- [Adding support for Tap to Share to your app](./adding-support-for-tap-to-share-to-your-app.md)
  Request and share customer information on device.
### Configuring a session
- [init(configuration: CustomerEngagementSession.Configuration)](./customerengagementsession/init%28configuration%29.md)
  Creates a customer engagement session with the specified configuration.
- [CustomerEngagementSession.Configuration](./customerengagementsession/configuration-swift.struct.md)
  A set of configuration options for a customer engagement session.
- [let configuration: CustomerEngagementSession.Configuration](./customerengagementsession/configuration-swift.property.md)
  Configuration for this session.
- [func open(using: CustomerEngagement.Token?) async throws](./customerengagementsession/open%28using%29.md)
  Opens the engagement session.
- [func close() async throws](./customerengagementsession/close%28%29.md)
  Closes the engagement session.
- [CustomerEngagement.Token](./customerengagement/token.md)
  A token that authenticates access to a customer engagement session.
### Getting customer configuration
- [CustomerEngagementSession.CustomerConfiguration](./customerengagementsession/customerconfiguration-swift.struct.md)
  A structure that contains configuration details for the connected customer device.
- [var customerConfiguration: CustomerEngagementSession.CustomerConfiguration?](./customerengagementsession/customerconfiguration-swift.property.md)
  A structure containing configuration information of the customer device.
- [CustomerEngagementSession.PeerClientType](./customerengagementsession/peerclienttype.md)
  A value that indicates the type of connected peer client.
### Associating a customer and resuming a session
- [CustomerEngagementSession.Token](./customerengagementsession/token-swift.struct.md)
  A session token.
- [let token: CustomerEngagementSession.Token](./customerengagementsession/token-swift.property.md)
  The session token.
### Getting events during a session
- [CustomerEngagementSession.Event](./customerengagementsession/event.md)
  Events that occur during a customer engagement session.
- [let events: any AsyncSequence<CustomerEngagementSession.Event, Never>](./customerengagementsession/events.md)
  An asynchronous sequence of events that occur during the engagement session.
### Requesting and getting customer information
- [func requestCustomerInfo(for: CustomerEngagementSession.Purpose?, fields: [CustomerEngagementSession.Field], message: String?) async throws -> CustomerEngagement.CustomerInfo](./customerengagementsession/requestcustomerinfo%28for,fields,message%29.md)
  Opens a form so that the customer can share the contact information.
- [func requestAddress(for: CustomerEngagementSession.Purpose?, fields: [CustomerEngagementSession.Field], message: String?) async throws -> CustomerEngagement.Address](./customerengagementsession/requestaddress%28for,fields,message%29.md)
  Opens a form so that the customer can share the postal address and additionally collect email address and phone number.
- [func requestPayment(for: CustomerEngagement.ShoppingCartToken, using: PKPaymentRequest, delegate: any PKPaymentAuthorizationControllerDelegate) async throws -> Bool](./customerengagementsession/requestpayment%28for,using,delegate%29.md)
  Opens a form so a customer can select a payment option.
- [CustomerEngagementSession.Purpose](./customerengagementsession/purpose.md)
  The purpose of a customer information request.
- [CustomerEngagementSession.Field](./customerengagementsession/field.md)
  The contact information field in a customer request form.
### Requesting a sign-up
- [func requestSignup(for: CustomerEngagementSession.Purpose, fields: [CustomerEngagementSession.Field], message: String?, emailConsent: CustomerEngagementSession.ConsentOption, smsConsent: CustomerEngagementSession.ConsentOption, termsAndConditions: String?) async throws -> CustomerEngagement.SignUp](./customerengagementsession/requestsignup%28for,fields,message,emailconsent,smsconsent,termsandconditions%29.md)
  Opens a form so that the customer can share the contact information for the purpose of sign-up activity.
- [CustomerEngagementSession.ConsentOption](./customerengagementsession/consentoption.md)
  An option on the sign-up form to receive promotional emails and text messages.
### Reading shared customer information
- [CustomerEngagement.CustomerInfo](./customerengagement/customerinfo.md)
  A response structure that describes customer information.
- [CustomerEngagement.SignUp](./customerengagement/signup.md)
  Contact information and marketing consent selections a customer provides during a sign-up request.
- [CustomerEngagement.Address](./customerengagement/address.md)
  A customer’s address collected during a customer engagement session.
### Updating the customer status and cart
- [func updateStatus(CustomerEngagement.Status) async throws](./customerengagementsession/updatestatus%28_%29.md)
  Updates the status on the customer’s screen.
- [func updateShoppingCart(CustomerEngagement.ShoppingCart) async throws -> CustomerEngagement.ShoppingCartToken](./customerengagementsession/updateshoppingcart%28_%29.md)
  Updates the shopping cart on the customer’s device.
- [CustomerEngagement.Status](./customerengagement/status.md)
  A predefined set of customer engagement screen states.
- [CustomerEngagement.ShoppingCart](./customerengagement/shoppingcart.md)
  A structure that describes the shopping cart content.
- [CustomerEngagement.ShoppingCartToken](./customerengagement/shoppingcarttoken.md)
  A token referencing the shopping cart.
### Adding a pass to Wallet
- [func addPass(Data) async throws -> Bool](./customerengagementsession/addpass%28_%29.md)
  Asks the customer to confirm adding a Pass to Wallet.
### Handling errors
- [CustomerEngagementSession.Error](./customerengagementsession/error.md)
  Errors that can occur during the engagement session.

## Relationships

### Conforms To
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Customer engagement
- [Customer engagement](./customer-engagement.md)
  Exchange information with customers, such as sign-ups, shopping carts, and payments, with Tap to Share.
- [enum CustomerEngagement](./customerengagement.md)
  An enumeration of the shared data between the merchant and customer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/customerengagementsession)*