# MTRWindowCoveringClusterGoToTiltPercentageParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Go To Tilt Percentage command in the Window Covering cluster, which sets the tilt position of the covering as a percentage.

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
class MTRWindowCoveringClusterGoToTiltPercentageParams
```

```objc
@interface MTRWindowCoveringClusterGoToTiltPercentageParams : NSObject
```

## Overview

Pass an instance of this type to the [`goToTiltPercentage(with:completion:)`](./mtrbaseclusterwindowcovering/gototiltpercentage%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var serverSideProcessingTimeout: NSNumber?](./mtrwindowcoveringclustergototiltpercentageparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var tiltPercent100thsValue: NSNumber](./mtrwindowcoveringclustergototiltpercentageparams/tiltpercent100thsvalue.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrwindowcoveringclustergototiltpercentageparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrwindowcoveringclustergototiltpercentageparams)*