# MTRMessagesClusterPresentMessagesRequestParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Present Messages Request command in the Messages cluster, which requests that a device present a message.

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
class MTRMessagesClusterPresentMessagesRequestParams
```

```objc
@interface MTRMessagesClusterPresentMessagesRequestParams : NSObject
```

## Topics

### Instance Properties
- [var duration: NSNumber?](./mtrmessagesclusterpresentmessagesrequestparams/duration.md)
- [var messageControl: NSNumber](./mtrmessagesclusterpresentmessagesrequestparams/messagecontrol.md)
- [var messageID: Data](./mtrmessagesclusterpresentmessagesrequestparams/messageid.md)
- [var messageText: String](./mtrmessagesclusterpresentmessagesrequestparams/messagetext.md)
- [var priority: NSNumber](./mtrmessagesclusterpresentmessagesrequestparams/priority.md)
- [var responses: [Any]?](./mtrmessagesclusterpresentmessagesrequestparams/responses.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrmessagesclusterpresentmessagesrequestparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var startTime: NSNumber?](./mtrmessagesclusterpresentmessagesrequestparams/starttime.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrmessagesclusterpresentmessagesrequestparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrmessagesclusterpresentmessagesrequestparams)*