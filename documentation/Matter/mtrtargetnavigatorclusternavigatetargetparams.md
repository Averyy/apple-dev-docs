# MTRTargetNavigatorClusterNavigateTargetParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Navigate Target command in the Target Navigator cluster, which navigates the user interface to a target.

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
class MTRTargetNavigatorClusterNavigateTargetParams
```

```objc
@interface MTRTargetNavigatorClusterNavigateTargetParams : NSObject
```

## Topics

### Instance Properties
- [var data: String?](./mtrtargetnavigatorclusternavigatetargetparams/data.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrtargetnavigatorclusternavigatetargetparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var target: NSNumber](./mtrtargetnavigatorclusternavigatetargetparams/target.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrtargetnavigatorclusternavigatetargetparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrtargetnavigatorclusternavigatetargetparams)*