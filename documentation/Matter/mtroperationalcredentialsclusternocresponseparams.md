# MTROperationalCredentialsClusterNOCResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that commands such as Add NOC and Remove Fabric in the Operational Credentials cluster return, with a status code and fabric index.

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
class MTROperationalCredentialsClusterNOCResponseParams
```

```objc
@interface MTROperationalCredentialsClusterNOCResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtroperationalcredentialsclusternocresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var debugText: String?](./mtroperationalcredentialsclusternocresponseparams/debugtext.md)
- [var fabricIndex: NSNumber?](./mtroperationalcredentialsclusternocresponseparams/fabricindex.md)
- [var statusCode: NSNumber](./mtroperationalcredentialsclusternocresponseparams/statuscode.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtroperationalcredentialsclusternocresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtroperationalcredentialsclusternocresponseparams)*