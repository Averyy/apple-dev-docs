# MTRContentAppObserverClusterContentAppMessageParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Content App Message command in the Content App Observer cluster, which sends a message from a content app to an observer.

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
class MTRContentAppObserverClusterContentAppMessageParams
```

```objc
@interface MTRContentAppObserverClusterContentAppMessageParams : NSObject
```

## Topics

### Instance Properties
- [var data: String?](./mtrcontentappobserverclustercontentappmessageparams/data.md)
- [var encodingHint: String](./mtrcontentappobserverclustercontentappmessageparams/encodinghint.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcontentappobserverclustercontentappmessageparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcontentappobserverclustercontentappmessageparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcontentappobserverclustercontentappmessageparams)*