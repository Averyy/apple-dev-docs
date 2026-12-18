# close()

**Framework**: Proximity Reader  
**Kind**: method  
**Role**: Instance Method

Closes the engagement session.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+

## Declaration

```swift
final func close() async throws
```

## Mentions

- [Adding support for Tap to Share to your app](../adding-support-for-tap-to-share-to-your-app.md)

## Discussion

When this device disconnects, any paired device that is still connected receives a notification to close its side of the session.

## See Also

### Configuring a session
- [init(configuration: CustomerEngagementSession.Configuration)](./init%28configuration%29.md)
  Creates a customer engagement session with the specified configuration.
- [CustomerEngagementSession.Configuration](./configuration-swift.struct.md)
  A set of configuration options for a customer engagement session.
- [let configuration: CustomerEngagementSession.Configuration](./configuration-swift.property.md)
  Configuration for this session.
- [func open(using: CustomerEngagement.Token?) async throws](./open%28using%29.md)
  Opens the engagement session.
- [CustomerEngagement.Token](../customerengagement/token.md)
  A token that authenticates access to a customer engagement session.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/customerengagementsession/close())*