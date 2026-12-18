# MTRChannelClusterGetProgramGuideParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Get Program Guide command in the Channel cluster, which retrieves program guide entries that match filter criteria.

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
class MTRChannelClusterGetProgramGuideParams
```

```objc
@interface MTRChannelClusterGetProgramGuideParams : NSObject
```

## Topics

### Instance Properties
- [var channelList: [Any]?](./mtrchannelclustergetprogramguideparams/channellist.md)
- [var data: Data?](./mtrchannelclustergetprogramguideparams/data.md)
- [var endTime: NSNumber?](./mtrchannelclustergetprogramguideparams/endtime.md)
- [var pageToken: MTRChannelClusterPageTokenStruct?](./mtrchannelclustergetprogramguideparams/pagetoken.md)
- [var recordingFlag: NSNumber?](./mtrchannelclustergetprogramguideparams/recordingflag.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrchannelclustergetprogramguideparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var startTime: NSNumber?](./mtrchannelclustergetprogramguideparams/starttime.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrchannelclustergetprogramguideparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrchannelclustergetprogramguideparams)*