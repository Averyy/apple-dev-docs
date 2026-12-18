# MTRGroupsClusterAddGroupResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Add Group command in the Groups cluster returns, which carries a status and the group ID.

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
class MTRGroupsClusterAddGroupResponseParams
```

```objc
@interface MTRGroupsClusterAddGroupResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrgroupsclusteraddgroupresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var groupID: NSNumber](./mtrgroupsclusteraddgroupresponseparams/groupid-9qo3m.md)
- [var groupId: NSNumber](./mtrgroupsclusteraddgroupresponseparams/groupid-9qo4i.md)
- [var status: NSNumber](./mtrgroupsclusteraddgroupresponseparams/status.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrgroupsclusteraddgroupresponseparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrgroupsclusteraddgroupresponseparams)*