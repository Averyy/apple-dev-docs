# MTRColorControlClusterStepHueParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Step Hue command in the Color Control cluster, which changes the hue of a device by a relative step over a transition time.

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
class MTRColorControlClusterStepHueParams
```

```objc
@interface MTRColorControlClusterStepHueParams : NSObject
```

## Overview

Pass an instance of this type to the [`stepHue(with:completion:)`](./mtrbaseclustercolorcontrol/stephue%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var optionsMask: NSNumber](./mtrcolorcontrolclusterstephueparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrcolorcontrolclusterstephueparams/optionsoverride.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcolorcontrolclusterstephueparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var stepMode: NSNumber](./mtrcolorcontrolclusterstephueparams/stepmode.md)
- [var stepSize: NSNumber](./mtrcolorcontrolclusterstephueparams/stepsize.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcolorcontrolclusterstephueparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transitionTime: NSNumber](./mtrcolorcontrolclusterstephueparams/transitiontime.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcolorcontrolclusterstephueparams)*