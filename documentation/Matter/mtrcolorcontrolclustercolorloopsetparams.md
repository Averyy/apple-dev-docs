# MTRColorControlClusterColorLoopSetParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Color Loop Set command in the Color Control cluster, which activates a color loop that cycles a light through its hues.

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
class MTRColorControlClusterColorLoopSetParams
```

```objc
@interface MTRColorControlClusterColorLoopSetParams : NSObject
```

## Topics

### Instance Properties
- [var action: NSNumber](./mtrcolorcontrolclustercolorloopsetparams/action.md)
- [var direction: NSNumber](./mtrcolorcontrolclustercolorloopsetparams/direction.md)
- [var optionsMask: NSNumber](./mtrcolorcontrolclustercolorloopsetparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrcolorcontrolclustercolorloopsetparams/optionsoverride.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcolorcontrolclustercolorloopsetparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var startHue: NSNumber](./mtrcolorcontrolclustercolorloopsetparams/starthue.md)
- [var time: NSNumber](./mtrcolorcontrolclustercolorloopsetparams/time.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcolorcontrolclustercolorloopsetparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var updateFlags: NSNumber](./mtrcolorcontrolclustercolorloopsetparams/updateflags.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcolorcontrolclustercolorloopsetparams)*