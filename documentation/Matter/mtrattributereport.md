# MTRAttributeReport

**Framework**: Matter  
**Kind**: class  
**Role**: Class

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
class MTRAttributeReport
```

```objc
@interface MTRAttributeReport : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrattributereport/init%28responsevalue%29.md)
### Instance Properties
- [var error: (any Error)?](./mtrattributereport/error.md)
  If this specific path resulted in an error, the error (in the MTRInteractionErrorDomain or MTRErrorDomain) that corresponds to this path.
- [var path: MTRAttributePath](./mtrattributereport/path.md)
- [var value: Any?](./mtrattributereport/value.md)
  value will be nil in the following cases:

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrattributereport)*