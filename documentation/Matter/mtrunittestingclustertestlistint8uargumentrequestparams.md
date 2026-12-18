# MTRUnitTestingClusterTestListInt8UArgumentRequestParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Test List Int8U Argument Request command in the Unit Testing cluster, which sends a list of 8-bit unsigned integers.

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
class MTRUnitTestingClusterTestListInt8UArgumentRequestParams
```

```objc
@interface MTRUnitTestingClusterTestListInt8UArgumentRequestParams : NSObject
```

## Topics

### Instance Properties
- [var arg1: [Any]](./mtrunittestingclustertestlistint8uargumentrequestparams/arg1.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrunittestingclustertestlistint8uargumentrequestparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrunittestingclustertestlistint8uargumentrequestparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Inherited By
- [MTRTestClusterClusterTestListInt8UArgumentRequestParams](./mtrtestclusterclustertestlistint8uargumentrequestparams.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrunittestingclustertestlistint8uargumentrequestparams)*