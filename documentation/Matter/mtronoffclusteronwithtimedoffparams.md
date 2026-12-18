# MTROnOffClusterOnWithTimedOffParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the On With Timed Off command in the On/Off cluster, which turns a device on for a specific duration.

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
class MTROnOffClusterOnWithTimedOffParams
```

```objc
@interface MTROnOffClusterOnWithTimedOffParams : NSObject
```

## Overview

Pass an instance of this type to the [`onWithTimedOff(with:completion:)`](./mtrbaseclusteronoff/onwithtimedoff%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var offWaitTime: NSNumber](./mtronoffclusteronwithtimedoffparams/offwaittime.md)
- [var onOffControl: NSNumber](./mtronoffclusteronwithtimedoffparams/onoffcontrol.md)
- [var onTime: NSNumber](./mtronoffclusteronwithtimedoffparams/ontime.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtronoffclusteronwithtimedoffparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtronoffclusteronwithtimedoffparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtronoffclusteronwithtimedoffparams)*