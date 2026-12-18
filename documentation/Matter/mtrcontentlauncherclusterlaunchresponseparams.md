# MTRContentLauncherClusterLaunchResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Launch Content and Launch URL commands in the Content Launcher cluster return, which carries a status and optional data.

**Availability**:
- iOS 16.1+ - Deprecated in 16.4
- iPadOS 16.1+ - Deprecated in 16.4
- Mac Catalyst 16.1+ - Deprecated in 16.4
- macOS 13.0+ - Deprecated in 13.3
- tvOS 16.1+ - Deprecated in 16.4
- visionOS 1.0+ - Deprecated in 1.0
- watchOS 9.1+ - Deprecated in 9.4

> **Deprecated**: Please use MTRContentLauncherClusterLauncherResponseParams

## Declaration

```swift
class MTRContentLauncherClusterLaunchResponseParams
```

```objc
@interface MTRContentLauncherClusterLaunchResponseParams : MTRContentLauncherClusterLauncherResponseParams
```

## Topics

### Instance Properties
- [var data: String?](./mtrcontentlauncherclusterlaunchresponseparams/data.md)
- [var status: NSNumber](./mtrcontentlauncherclusterlaunchresponseparams/status.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcontentlauncherclusterlaunchresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

## Relationships

### Inherits From
- [MTRContentLauncherClusterLauncherResponseParams](./mtrcontentlauncherclusterlauncherresponseparams.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcontentlauncherclusterlaunchresponseparams)*