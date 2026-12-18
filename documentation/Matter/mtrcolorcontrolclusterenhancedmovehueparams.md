# MTRColorControlClusterEnhancedMoveHueParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Enhanced Move Hue command in the Color Control cluster, which starts a continuous transition from a light’s current hue.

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
class MTRColorControlClusterEnhancedMoveHueParams
```

```objc
@interface MTRColorControlClusterEnhancedMoveHueParams : NSObject
```

## Topics

### Instance Properties
- [var moveMode: NSNumber](./mtrcolorcontrolclusterenhancedmovehueparams/movemode.md)
- [var optionsMask: NSNumber](./mtrcolorcontrolclusterenhancedmovehueparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrcolorcontrolclusterenhancedmovehueparams/optionsoverride.md)
- [var rate: NSNumber](./mtrcolorcontrolclusterenhancedmovehueparams/rate.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcolorcontrolclusterenhancedmovehueparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcolorcontrolclusterenhancedmovehueparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcolorcontrolclusterenhancedmovehueparams)*