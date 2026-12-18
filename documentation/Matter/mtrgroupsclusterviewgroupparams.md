# MTRGroupsClusterViewGroupParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the View Group command in the Groups cluster, which retrieves the name of a group that an endpoint belongs to.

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
class MTRGroupsClusterViewGroupParams
```

```objc
@interface MTRGroupsClusterViewGroupParams : NSObject
```

## Overview

Pass an instance of this type to the [`viewGroup(with:completion:)`](./mtrbaseclustergroups/viewgroup%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var groupID: NSNumber](./mtrgroupsclusterviewgroupparams/groupid-4nbva.md)
- [var groupId: NSNumber](./mtrgroupsclusterviewgroupparams/groupid-4nbw6.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrgroupsclusterviewgroupparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrgroupsclusterviewgroupparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrgroupsclusterviewgroupparams)*