# MTRGroupsClusterViewGroupResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the View Group command in the Groups cluster returns, which carries a status, the group ID, and the group name.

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
class MTRGroupsClusterViewGroupResponseParams
```

```objc
@interface MTRGroupsClusterViewGroupResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrgroupsclusterviewgroupresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var groupID: NSNumber](./mtrgroupsclusterviewgroupresponseparams/groupid-7jt17.md)
- [var groupId: NSNumber](./mtrgroupsclusterviewgroupresponseparams/groupid-7jt0b.md)
- [var groupName: String](./mtrgroupsclusterviewgroupresponseparams/groupname.md)
- [var status: NSNumber](./mtrgroupsclusterviewgroupresponseparams/status.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrgroupsclusterviewgroupresponseparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrgroupsclusterviewgroupresponseparams)*