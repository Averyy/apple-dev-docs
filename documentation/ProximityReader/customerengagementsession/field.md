# CustomerEngagementSession.Field

**Framework**: Proximity Reader  
**Kind**: enum  
**Role**: Enumeration

The contact information field in a customer request form.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+

## Declaration

```swift
enum Field
```

## Topics

### Enumeration Cases
- [CustomerEngagementSession.Field.emailAddress](./field/emailaddress.md)
  A field for the customer’s email address.
- [CustomerEngagementSession.Field.pass](./field/pass.md)
  A field for the customer’s Wallet pass.
- [CustomerEngagementSession.Field.phoneNumber](./field/phonenumber.md)
  A field for the customer’s phone number.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Requesting and getting customer information
- [func requestCustomerInfo(for: CustomerEngagementSession.Purpose?, fields: [CustomerEngagementSession.Field], message: String?) async throws -> CustomerEngagement.CustomerInfo](./requestcustomerinfo%28for,fields,message%29.md)
  Opens a form so that the customer can share the contact information.
- [func requestAddress(for: CustomerEngagementSession.Purpose?, fields: [CustomerEngagementSession.Field], message: String?) async throws -> CustomerEngagement.Address](./requestaddress%28for,fields,message%29.md)
  Opens a form so that the customer can share the postal address and additionally collect email address and phone number.
- [func requestPayment(for: CustomerEngagement.ShoppingCartToken, using: PKPaymentRequest, delegate: any PKPaymentAuthorizationControllerDelegate) async throws -> Bool](./requestpayment%28for,using,delegate%29.md)
  Opens a form so a customer can select a payment option.
- [CustomerEngagementSession.Purpose](./purpose.md)
  The purpose of a customer information request.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/customerengagementsession/field)*