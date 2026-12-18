# MTRGroupKeyManagementClusterKeySetReadAllIndicesParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Key Set Read All Indices command in the Group Key Management cluster, which lists the group key sets for the fabric.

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
class MTRGroupKeyManagementClusterKeySetReadAllIndicesParams
```

```objc
@interface MTRGroupKeyManagementClusterKeySetReadAllIndicesParams : NSObject
```

## Topics

### Instance Properties
- [var groupKeySetIDs: [Any]](./mtrgroupkeymanagementclusterkeysetreadallindicesparams/groupkeysetids.md)
  This command used to incorrectly have a groupKeySetIDs field.
- [var serverSideProcessingTimeout: NSNumber?](./mtrgroupkeymanagementclusterkeysetreadallindicesparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrgroupkeymanagementclusterkeysetreadallindicesparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrgroupkeymanagementclusterkeysetreadallindicesparams)*