# open(using:)

**Framework**: Proximity Reader  
**Kind**: method  
**Role**: Instance Method

Opens the engagement session.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+

## Declaration

```swift
final func open(using token: CustomerEngagement.Token? = nil) async throws
```

## Mentions

- [Adding support for Tap to Share to your app](../adding-support-for-tap-to-share-to-your-app.md)

## Discussion

> **Throws**: [`CustomerEngagementSession.Error`](./error.md) if the open request fails. This method can also throw `Foundation/URLError`.

## Parameters

- `token`: `The Customer Engagement token used to authenticate your credentials. If you omit the token, you must have already created a valid [`PaymentCardReaderSession`](../paymentcardreadersession.md) before calling this method.

## See Also

### Configuring a session
- [init(configuration: CustomerEngagementSession.Configuration)](./init%28configuration%29.md)
  Creates a customer engagement session with the specified configuration.
- [CustomerEngagementSession.Configuration](./configuration-swift.struct.md)
  A set of configuration options for a customer engagement session.
- [let configuration: CustomerEngagementSession.Configuration](./configuration-swift.property.md)
  Configuration for this session.
- [func close() async throws](./close%28%29.md)
  Closes the engagement session.
- [CustomerEngagement.Token](../customerengagement/token.md)
  A token that authenticates access to a customer engagement session.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/customerengagementsession/open(using:))*