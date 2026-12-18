# MTRColorControlClusterMoveToColorParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Move To Color command in the Color Control cluster, which changes the color of a device to a target value over a transition time.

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
class MTRColorControlClusterMoveToColorParams
```

```objc
@interface MTRColorControlClusterMoveToColorParams : NSObject
```

## Overview

Pass an instance of this type to the [`moveToColor(with:completion:)`](./mtrbaseclustercolorcontrol/movetocolor%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var colorX: NSNumber](./mtrcolorcontrolclustermovetocolorparams/colorx.md)
- [var colorY: NSNumber](./mtrcolorcontrolclustermovetocolorparams/colory.md)
- [var optionsMask: NSNumber](./mtrcolorcontrolclustermovetocolorparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrcolorcontrolclustermovetocolorparams/optionsoverride.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcolorcontrolclustermovetocolorparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcolorcontrolclustermovetocolorparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transitionTime: NSNumber](./mtrcolorcontrolclustermovetocolorparams/transitiontime.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcolorcontrolclustermovetocolorparams)*