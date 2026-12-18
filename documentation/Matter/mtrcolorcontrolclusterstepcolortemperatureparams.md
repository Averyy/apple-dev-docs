# MTRColorControlClusterStepColorTemperatureParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Step Color Temperature command in the Color Control cluster, which steps a light’s color temperature by a step size.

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
class MTRColorControlClusterStepColorTemperatureParams
```

```objc
@interface MTRColorControlClusterStepColorTemperatureParams : NSObject
```

## Topics

### Instance Properties
- [var colorTemperatureMaximumMireds: NSNumber](./mtrcolorcontrolclusterstepcolortemperatureparams/colortemperaturemaximummireds.md)
- [var colorTemperatureMinimumMireds: NSNumber](./mtrcolorcontrolclusterstepcolortemperatureparams/colortemperatureminimummireds.md)
- [var optionsMask: NSNumber](./mtrcolorcontrolclusterstepcolortemperatureparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrcolorcontrolclusterstepcolortemperatureparams/optionsoverride.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcolorcontrolclusterstepcolortemperatureparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var stepMode: NSNumber](./mtrcolorcontrolclusterstepcolortemperatureparams/stepmode.md)
- [var stepSize: NSNumber](./mtrcolorcontrolclusterstepcolortemperatureparams/stepsize.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcolorcontrolclusterstepcolortemperatureparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transitionTime: NSNumber](./mtrcolorcontrolclusterstepcolortemperatureparams/transitiontime.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcolorcontrolclusterstepcolortemperatureparams)*