# MTRContentLauncherClusterLaunchContentParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Launch Content command in the Content Launcher cluster, which launches content that matches search criteria.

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
class MTRContentLauncherClusterLaunchContentParams
```

```objc
@interface MTRContentLauncherClusterLaunchContentParams : NSObject
```

## Topics

### Instance Properties
- [var autoPlay: NSNumber](./mtrcontentlauncherclusterlaunchcontentparams/autoplay.md)
- [var data: String?](./mtrcontentlauncherclusterlaunchcontentparams/data.md)
- [var search: MTRContentLauncherClusterContentSearchStruct](./mtrcontentlauncherclusterlaunchcontentparams/search.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcontentlauncherclusterlaunchcontentparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcontentlauncherclusterlaunchcontentparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var useCurrentContext: NSNumber?](./mtrcontentlauncherclusterlaunchcontentparams/usecurrentcontext.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcontentlauncherclusterlaunchcontentparams)*