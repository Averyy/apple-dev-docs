# MTRLevelControlClusterStepWithOnOffParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Step With On Off command in the Level Control cluster, which also updates whether a device is on or off.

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
class MTRLevelControlClusterStepWithOnOffParams
```

```objc
@interface MTRLevelControlClusterStepWithOnOffParams : NSObject
```

## Topics

### Instance Properties
- [var optionsMask: NSNumber](./mtrlevelcontrolclusterstepwithonoffparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrlevelcontrolclusterstepwithonoffparams/optionsoverride.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrlevelcontrolclusterstepwithonoffparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var stepMode: NSNumber](./mtrlevelcontrolclusterstepwithonoffparams/stepmode.md)
- [var stepSize: NSNumber](./mtrlevelcontrolclusterstepwithonoffparams/stepsize.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrlevelcontrolclusterstepwithonoffparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transitionTime: NSNumber?](./mtrlevelcontrolclusterstepwithonoffparams/transitiontime.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrlevelcontrolclusterstepwithonoffparams)*