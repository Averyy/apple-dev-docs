# MTRChannelClusterChangeChannelByNumberParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Change Channel By Number command in the Channel cluster, which changes to the channel with a major and minor number.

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
class MTRChannelClusterChangeChannelByNumberParams
```

```objc
@interface MTRChannelClusterChangeChannelByNumberParams : NSObject
```

## Topics

### Instance Properties
- [var majorNumber: NSNumber](./mtrchannelclusterchangechannelbynumberparams/majornumber.md)
- [var minorNumber: NSNumber](./mtrchannelclusterchangechannelbynumberparams/minornumber.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrchannelclusterchangechannelbynumberparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrchannelclusterchangechannelbynumberparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrchannelclusterchangechannelbynumberparams)*