# MTRChannelClusterCancelRecordProgramParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Cancel Record Program command in the Channel cluster, which cancels the recording of a program or series.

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
class MTRChannelClusterCancelRecordProgramParams
```

```objc
@interface MTRChannelClusterCancelRecordProgramParams : NSObject
```

## Topics

### Instance Properties
- [var data: Data](./mtrchannelclustercancelrecordprogramparams/data.md)
- [var programIdentifier: String](./mtrchannelclustercancelrecordprogramparams/programidentifier.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrchannelclustercancelrecordprogramparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var shouldRecordSeries: NSNumber](./mtrchannelclustercancelrecordprogramparams/shouldrecordseries.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrchannelclustercancelrecordprogramparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrchannelclustercancelrecordprogramparams)*