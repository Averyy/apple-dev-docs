# MTRLevelControlClusterMoveWithOnOffParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Move With On Off command in the Level Control cluster, which also updates whether a device is on or off.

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
class MTRLevelControlClusterMoveWithOnOffParams
```

```objc
@interface MTRLevelControlClusterMoveWithOnOffParams : NSObject
```

## Topics

### Instance Properties
- [var moveMode: NSNumber](./mtrlevelcontrolclustermovewithonoffparams/movemode.md)
- [var optionsMask: NSNumber](./mtrlevelcontrolclustermovewithonoffparams/optionsmask.md)
- [var optionsOverride: NSNumber](./mtrlevelcontrolclustermovewithonoffparams/optionsoverride.md)
- [var rate: NSNumber?](./mtrlevelcontrolclustermovewithonoffparams/rate.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrlevelcontrolclustermovewithonoffparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrlevelcontrolclustermovewithonoffparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrlevelcontrolclustermovewithonoffparams)*