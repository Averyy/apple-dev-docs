# MTRContentLauncherClusterLauncherResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Launch Content and Launch URL commands in the Content Launcher cluster return, which carries a status and optional data.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
class MTRContentLauncherClusterLauncherResponseParams
```

```objc
@interface MTRContentLauncherClusterLauncherResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrcontentlauncherclusterlauncherresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var data: String?](./mtrcontentlauncherclusterlauncherresponseparams/data.md)
- [var status: NSNumber](./mtrcontentlauncherclusterlauncherresponseparams/status.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcontentlauncherclusterlauncherresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Inherited By
- [MTRContentLauncherClusterLaunchResponseParams](./mtrcontentlauncherclusterlaunchresponseparams.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcontentlauncherclusterlauncherresponseparams)*