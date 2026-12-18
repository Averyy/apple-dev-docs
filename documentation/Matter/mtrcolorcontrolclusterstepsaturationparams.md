# MTRColorControlClusterStepSaturationParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Step Saturation command in the Color Control cluster, which changes the saturation of a device by a relative step over a transition time.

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
class MTRColorControlClusterStepSaturationParams
```

```objc
@interface MTRColorControlClusterStepSaturationParams : NSObject
```

## Overview

Pass an instance of this type to the [`stepSaturation(with:completion:)`](./mtrbaseclustercolorcontrol/stepsaturation%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var optionsMask: NSNumber](./mtrcolorcontrolclusterstepsaturationparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrcolorcontrolclusterstepsaturationparams/optionsoverride.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcolorcontrolclusterstepsaturationparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var stepMode: NSNumber](./mtrcolorcontrolclusterstepsaturationparams/stepmode.md)
- [var stepSize: NSNumber](./mtrcolorcontrolclusterstepsaturationparams/stepsize.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcolorcontrolclusterstepsaturationparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transitionTime: NSNumber](./mtrcolorcontrolclusterstepsaturationparams/transitiontime.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcolorcontrolclusterstepsaturationparams)*