# MTRGroupKeyManagementClusterKeySetReadAllIndicesResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Key Set Read All Indices command in the Group Key Management cluster returns, which carries the group key set IDs.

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
class MTRGroupKeyManagementClusterKeySetReadAllIndicesResponseParams
```

```objc
@interface MTRGroupKeyManagementClusterKeySetReadAllIndicesResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrgroupkeymanagementclusterkeysetreadallindicesresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var groupKeySetIDs: [Any]](./mtrgroupkeymanagementclusterkeysetreadallindicesresponseparams/groupkeysetids.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrgroupkeymanagementclusterkeysetreadallindicesresponseparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrgroupkeymanagementclusterkeysetreadallindicesresponseparams)*