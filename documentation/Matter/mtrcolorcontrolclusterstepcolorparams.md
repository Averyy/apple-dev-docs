# MTRColorControlClusterStepColorParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Step Color command in the Color Control cluster, which changes the color of a device by a relative step over a transition time.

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
class MTRColorControlClusterStepColorParams
```

```objc
@interface MTRColorControlClusterStepColorParams : NSObject
```

## Overview

Pass an instance of this type to the [`stepColor(with:completion:)`](./mtrbaseclustercolorcontrol/stepcolor%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var optionsMask: NSNumber](./mtrcolorcontrolclusterstepcolorparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrcolorcontrolclusterstepcolorparams/optionsoverride.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcolorcontrolclusterstepcolorparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var stepX: NSNumber](./mtrcolorcontrolclusterstepcolorparams/stepx.md)
- [var stepY: NSNumber](./mtrcolorcontrolclusterstepcolorparams/stepy.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcolorcontrolclusterstepcolorparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transitionTime: NSNumber](./mtrcolorcontrolclusterstepcolorparams/transitiontime.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcolorcontrolclusterstepcolorparams)*