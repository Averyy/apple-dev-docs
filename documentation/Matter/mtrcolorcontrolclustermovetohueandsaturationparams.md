# MTRColorControlClusterMoveToHueAndSaturationParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Move To Hue And Saturation command in the Color Control cluster, which moves a device to a requested hue and saturation.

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
class MTRColorControlClusterMoveToHueAndSaturationParams
```

```objc
@interface MTRColorControlClusterMoveToHueAndSaturationParams : NSObject
```

## Topics

### Instance Properties
- [var hue: NSNumber](./mtrcolorcontrolclustermovetohueandsaturationparams/hue.md)
- [var optionsMask: NSNumber](./mtrcolorcontrolclustermovetohueandsaturationparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrcolorcontrolclustermovetohueandsaturationparams/optionsoverride.md)
- [var saturation: NSNumber](./mtrcolorcontrolclustermovetohueandsaturationparams/saturation.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcolorcontrolclustermovetohueandsaturationparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcolorcontrolclustermovetohueandsaturationparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transitionTime: NSNumber](./mtrcolorcontrolclustermovetohueandsaturationparams/transitiontime.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcolorcontrolclustermovetohueandsaturationparams)*