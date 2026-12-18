# CustomerEngagementSession.ConsentOption

**Framework**: Proximity Reader  
**Kind**: enum  
**Role**: Enumeration

An option on the sign-up form to receive promotional emails and text messages.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+

## Declaration

```swift
enum ConsentOption
```

## Topics

### Enumeration Cases
- [CustomerEngagementSession.ConsentOption.hidden](./consentoption/hidden.md)
  Hides the option.
- [CustomerEngagementSession.ConsentOption.preSelected](./consentoption/preselected.md)
  Shows the customer the receive promotions option with a default preference.
- [CustomerEngagementSession.ConsentOption.visible](./consentoption/visible.md)
  Shows the option with no default selected.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Requesting a sign-up
- [func requestSignup(for: CustomerEngagementSession.Purpose, fields: [CustomerEngagementSession.Field], message: String?, emailConsent: CustomerEngagementSession.ConsentOption, smsConsent: CustomerEngagementSession.ConsentOption, termsAndConditions: String?) async throws -> CustomerEngagement.SignUp](./requestsignup%28for,fields,message,emailconsent,smsconsent,termsandconditions%29.md)
  Opens a form so that the customer can share the contact information for the purpose of sign-up activity.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/customerengagementsession/consentoption)*