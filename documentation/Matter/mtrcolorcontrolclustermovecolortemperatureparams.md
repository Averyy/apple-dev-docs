# MTRColorControlClusterMoveColorTemperatureParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Move Color Temperature command in the Color Control cluster, which moves a light’s color temperature at a set rate.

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
class MTRColorControlClusterMoveColorTemperatureParams
```

```objc
@interface MTRColorControlClusterMoveColorTemperatureParams : NSObject
```

## Topics

### Instance Properties
- [var colorTemperatureMaximumMireds: NSNumber](./mtrcolorcontrolclustermovecolortemperatureparams/colortemperaturemaximummireds.md)
- [var colorTemperatureMinimumMireds: NSNumber](./mtrcolorcontrolclustermovecolortemperatureparams/colortemperatureminimummireds.md)
- [var moveMode: NSNumber](./mtrcolorcontrolclustermovecolortemperatureparams/movemode.md)
- [var optionsMask: NSNumber](./mtrcolorcontrolclustermovecolortemperatureparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrcolorcontrolclustermovecolortemperatureparams/optionsoverride.md)
- [var rate: NSNumber](./mtrcolorcontrolclustermovecolortemperatureparams/rate.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcolorcontrolclustermovecolortemperatureparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcolorcontrolclustermovecolortemperatureparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcolorcontrolclustermovecolortemperatureparams)*