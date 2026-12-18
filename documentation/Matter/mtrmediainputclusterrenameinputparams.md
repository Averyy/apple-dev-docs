# MTRMediaInputClusterRenameInputParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Rename Input command in the Media Input cluster, which renames the input at a specific index in the input list.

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
class MTRMediaInputClusterRenameInputParams
```

```objc
@interface MTRMediaInputClusterRenameInputParams : NSObject
```

## Topics

### Instance Properties
- [var index: NSNumber](./mtrmediainputclusterrenameinputparams/index.md)
- [var name: String](./mtrmediainputclusterrenameinputparams/name.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrmediainputclusterrenameinputparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrmediainputclusterrenameinputparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrmediainputclusterrenameinputparams)*