# MTRRVCRunModeClusterChangeToModeParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Change To Mode command in the Robotic Vacuum Cleaner (RVC) Run Mode cluster, which changes the run mode.

**Availability**:
- iOS 17.4+
- iPadOS 17.4+
- Mac Catalyst 17.4+
- macOS 14.4+
- tvOS 17.4+
- visionOS 1.1+
- watchOS 10.4+

## Declaration

```swift
class MTRRVCRunModeClusterChangeToModeParams
```

```objc
@interface MTRRVCRunModeClusterChangeToModeParams : NSObject
```

## Topics

### Instance Properties
- [var newMode: NSNumber](./mtrrvcrunmodeclusterchangetomodeparams/newmode.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrrvcrunmodeclusterchangetomodeparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrrvcrunmodeclusterchangetomodeparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrrvcrunmodeclusterchangetomodeparams)*