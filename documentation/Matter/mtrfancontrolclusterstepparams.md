# MTRFanControlClusterStepParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Step command in the Fan Control cluster, which speeds up or slows down the fan in steps.

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
class MTRFanControlClusterStepParams
```

```objc
@interface MTRFanControlClusterStepParams : NSObject
```

## Topics

### Instance Properties
- [var direction: NSNumber](./mtrfancontrolclusterstepparams/direction.md)
- [var lowestOff: NSNumber?](./mtrfancontrolclusterstepparams/lowestoff.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrfancontrolclusterstepparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrfancontrolclusterstepparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var wrap: NSNumber?](./mtrfancontrolclusterstepparams/wrap.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrfancontrolclusterstepparams)*