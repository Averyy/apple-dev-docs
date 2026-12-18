# MTRTimeSynchronizationClusterSetDSTOffsetParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Set DST Offset command in the Time Synchronization cluster, which sets the daylight saving time offsets.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+
- macOS 15.4+
- tvOS 18.4+
- visionOS 2.4+
- watchOS 11.4+

## Declaration

```swift
class MTRTimeSynchronizationClusterSetDSTOffsetParams
```

```objc
@interface MTRTimeSynchronizationClusterSetDSTOffsetParams : NSObject
```

## Topics

### Instance Properties
- [var dstOffset: [Any]](./mtrtimesynchronizationclustersetdstoffsetparams/dstoffset.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrtimesynchronizationclustersetdstoffsetparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrtimesynchronizationclustersetdstoffsetparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrtimesynchronizationclustersetdstoffsetparams)*