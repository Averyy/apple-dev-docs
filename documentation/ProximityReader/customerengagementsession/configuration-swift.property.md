# configuration

**Framework**: Proximity Reader  
**Kind**: property  
**Role**: Instance Property

Configuration for this session.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+

## Declaration

```swift
final let configuration: CustomerEngagementSession.Configuration
```

## See Also

### Configuring a session
- [init(configuration: CustomerEngagementSession.Configuration)](./init%28configuration%29.md)
  Creates a customer engagement session with the specified configuration.
- [CustomerEngagementSession.Configuration](./configuration-swift.struct.md)
  A set of configuration options for a customer engagement session.
- [func open(using: CustomerEngagement.Token?) async throws](./open%28using%29.md)
  Opens the engagement session.
- [func close() async throws](./close%28%29.md)
  Closes the engagement session.
- [CustomerEngagement.Token](../customerengagement/token.md)
  A token that authenticates access to a customer engagement session.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/customerengagementsession/configuration-swift.property)*