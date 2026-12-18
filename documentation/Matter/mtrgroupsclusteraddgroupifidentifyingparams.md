# MTRGroupsClusterAddGroupIfIdentifyingParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Add Group If Identifying command in the Groups cluster, which adds an endpoint to a group only while it’s identifying.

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
class MTRGroupsClusterAddGroupIfIdentifyingParams
```

```objc
@interface MTRGroupsClusterAddGroupIfIdentifyingParams : NSObject
```

## Overview

Pass an instance of this type to the [`addGroupIfIdentifying(with:completion:)`](./mtrbaseclustergroups/addgroupifidentifying%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var groupID: NSNumber](./mtrgroupsclusteraddgroupifidentifyingparams/groupid-1fuio.md)
- [var groupId: NSNumber](./mtrgroupsclusteraddgroupifidentifyingparams/groupid-1fujk.md)
- [var groupName: String](./mtrgroupsclusteraddgroupifidentifyingparams/groupname.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrgroupsclusteraddgroupifidentifyingparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrgroupsclusteraddgroupifidentifyingparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrgroupsclusteraddgroupifidentifyingparams)*