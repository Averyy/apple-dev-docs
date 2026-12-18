# MTRMediaInputClusterSelectInputParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Select Input command in the Media Input cluster, which changes to the input at a specific index in the input list.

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
class MTRMediaInputClusterSelectInputParams
```

```objc
@interface MTRMediaInputClusterSelectInputParams : NSObject
```

## Topics

### Instance Properties
- [var index: NSNumber](./mtrmediainputclusterselectinputparams/index.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrmediainputclusterselectinputparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrmediainputclusterselectinputparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrmediainputclusterselectinputparams)*