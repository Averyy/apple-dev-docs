# MTRColorControlClusterEnhancedStepHueParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Enhanced Step Hue command in the Color Control cluster, which moves a device’s hue in a stepped transition.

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
class MTRColorControlClusterEnhancedStepHueParams
```

```objc
@interface MTRColorControlClusterEnhancedStepHueParams : NSObject
```

## Topics

### Instance Properties
- [var optionsMask: NSNumber](./mtrcolorcontrolclusterenhancedstephueparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrcolorcontrolclusterenhancedstephueparams/optionsoverride.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcolorcontrolclusterenhancedstephueparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var stepMode: NSNumber](./mtrcolorcontrolclusterenhancedstephueparams/stepmode.md)
- [var stepSize: NSNumber](./mtrcolorcontrolclusterenhancedstephueparams/stepsize.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcolorcontrolclusterenhancedstephueparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transitionTime: NSNumber](./mtrcolorcontrolclusterenhancedstephueparams/transitiontime.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcolorcontrolclusterenhancedstephueparams)*