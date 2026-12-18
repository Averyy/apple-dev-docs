# MTRGroupsClusterRemoveGroupResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Remove Group command in the Groups cluster returns, which carries a status and the group ID.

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
class MTRGroupsClusterRemoveGroupResponseParams
```

```objc
@interface MTRGroupsClusterRemoveGroupResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrgroupsclusterremovegroupresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var groupID: NSNumber](./mtrgroupsclusterremovegroupresponseparams/groupid-5taii.md)
- [var groupId: NSNumber](./mtrgroupsclusterremovegroupresponseparams/groupid-5tahm.md)
- [var status: NSNumber](./mtrgroupsclusterremovegroupresponseparams/status.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrgroupsclusterremovegroupresponseparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrgroupsclusterremovegroupresponseparams)*