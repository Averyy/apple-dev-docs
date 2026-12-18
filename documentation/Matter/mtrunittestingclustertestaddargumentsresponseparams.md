# MTRUnitTestingClusterTestAddArgumentsResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Test Add Arguments command in the Unit Testing cluster returns, which carries the sum of the two arguments.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
class MTRUnitTestingClusterTestAddArgumentsResponseParams
```

```objc
@interface MTRUnitTestingClusterTestAddArgumentsResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrunittestingclustertestaddargumentsresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var returnValue: NSNumber](./mtrunittestingclustertestaddargumentsresponseparams/returnvalue.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrunittestingclustertestaddargumentsresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Inherited By
- [MTRTestClusterClusterTestAddArgumentsResponseParams](./mtrtestclusterclustertestaddargumentsresponseparams.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrunittestingclustertestaddargumentsresponseparams)*