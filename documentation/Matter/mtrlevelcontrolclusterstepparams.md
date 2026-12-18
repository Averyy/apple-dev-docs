# MTRLevelControlClusterStepParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Step command in the Level Control cluster, which changes the level of a device up or down by a specified step size.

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
class MTRLevelControlClusterStepParams
```

```objc
@interface MTRLevelControlClusterStepParams : NSObject
```

## Topics

### Instance Properties
- [var optionsMask: NSNumber](./mtrlevelcontrolclusterstepparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrlevelcontrolclusterstepparams/optionsoverride.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrlevelcontrolclusterstepparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var stepMode: NSNumber](./mtrlevelcontrolclusterstepparams/stepmode.md)
- [var stepSize: NSNumber](./mtrlevelcontrolclusterstepparams/stepsize.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrlevelcontrolclusterstepparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transitionTime: NSNumber?](./mtrlevelcontrolclusterstepparams/transitiontime.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrlevelcontrolclusterstepparams)*