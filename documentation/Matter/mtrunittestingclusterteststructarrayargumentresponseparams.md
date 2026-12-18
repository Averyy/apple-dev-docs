# MTRUnitTestingClusterTestStructArrayArgumentResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Test Struct Array Argument Request command in the Unit Testing cluster returns, with list and scalar values.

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
class MTRUnitTestingClusterTestStructArrayArgumentResponseParams
```

```objc
@interface MTRUnitTestingClusterTestStructArrayArgumentResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrunittestingclusterteststructarrayargumentresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var arg1: [Any]](./mtrunittestingclusterteststructarrayargumentresponseparams/arg1.md)
- [var arg2: [Any]](./mtrunittestingclusterteststructarrayargumentresponseparams/arg2.md)
- [var arg3: [Any]](./mtrunittestingclusterteststructarrayargumentresponseparams/arg3.md)
- [var arg4: [Any]](./mtrunittestingclusterteststructarrayargumentresponseparams/arg4.md)
- [var arg5: NSNumber](./mtrunittestingclusterteststructarrayargumentresponseparams/arg5.md)
- [var arg6: NSNumber](./mtrunittestingclusterteststructarrayargumentresponseparams/arg6.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrunittestingclusterteststructarrayargumentresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Inherited By
- [MTRTestClusterClusterTestStructArrayArgumentResponseParams](./mtrtestclusterclusterteststructarrayargumentresponseparams.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrunittestingclusterteststructarrayargumentresponseparams)*