# MTRLevelControlClusterMoveToLevelWithOnOffParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Move To Level With On Off command in the Level Control cluster, which also updates whether a device is on or off.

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
class MTRLevelControlClusterMoveToLevelWithOnOffParams
```

```objc
@interface MTRLevelControlClusterMoveToLevelWithOnOffParams : NSObject
```

## Topics

### Instance Properties
- [var level: NSNumber](./mtrlevelcontrolclustermovetolevelwithonoffparams/level.md)
- [var optionsMask: NSNumber](./mtrlevelcontrolclustermovetolevelwithonoffparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrlevelcontrolclustermovetolevelwithonoffparams/optionsoverride.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrlevelcontrolclustermovetolevelwithonoffparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrlevelcontrolclustermovetolevelwithonoffparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transitionTime: NSNumber?](./mtrlevelcontrolclustermovetolevelwithonoffparams/transitiontime.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrlevelcontrolclustermovetolevelwithonoffparams)*