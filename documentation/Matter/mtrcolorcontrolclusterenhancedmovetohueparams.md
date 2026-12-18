# MTRColorControlClusterEnhancedMoveToHueParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Enhanced Move To Hue command in the Color Control cluster, which moves a light smoothly to a target hue.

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
class MTRColorControlClusterEnhancedMoveToHueParams
```

```objc
@interface MTRColorControlClusterEnhancedMoveToHueParams : NSObject
```

## Topics

### Instance Properties
- [var direction: NSNumber](./mtrcolorcontrolclusterenhancedmovetohueparams/direction.md)
- [var enhancedHue: NSNumber](./mtrcolorcontrolclusterenhancedmovetohueparams/enhancedhue.md)
- [var optionsMask: NSNumber](./mtrcolorcontrolclusterenhancedmovetohueparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrcolorcontrolclusterenhancedmovetohueparams/optionsoverride.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcolorcontrolclusterenhancedmovetohueparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcolorcontrolclusterenhancedmovetohueparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transitionTime: NSNumber](./mtrcolorcontrolclusterenhancedmovetohueparams/transitiontime.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcolorcontrolclusterenhancedmovetohueparams)*