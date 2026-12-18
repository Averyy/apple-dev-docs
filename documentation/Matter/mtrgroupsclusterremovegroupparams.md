# MTRGroupsClusterRemoveGroupParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Remove Group command in the Groups cluster, which removes an endpoint from a group.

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
class MTRGroupsClusterRemoveGroupParams
```

```objc
@interface MTRGroupsClusterRemoveGroupParams : NSObject
```

## Overview

Pass an instance of this type to the [`removeGroup(with:completion:)`](./mtrbaseclustergroups/removegroup%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var groupID: NSNumber](./mtrgroupsclusterremovegroupparams/groupid-44m5l.md)
- [var groupId: NSNumber](./mtrgroupsclusterremovegroupparams/groupid-44m4p.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrgroupsclusterremovegroupparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrgroupsclusterremovegroupparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrgroupsclusterremovegroupparams)*