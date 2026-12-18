# MTRMediaInputClusterShowInputStatusParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Show Input Status command in the Media Input cluster, which displays the status of the input list on screen.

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
class MTRMediaInputClusterShowInputStatusParams
```

```objc
@interface MTRMediaInputClusterShowInputStatusParams : NSObject
```

## Topics

### Instance Properties
- [var serverSideProcessingTimeout: NSNumber?](./mtrmediainputclustershowinputstatusparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrmediainputclustershowinputstatusparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrmediainputclustershowinputstatusparams)*