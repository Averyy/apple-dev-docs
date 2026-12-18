# MTRContentLauncherClusterLaunchURLParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Launch URL command in the Content Launcher cluster, which launches content from a URL.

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
class MTRContentLauncherClusterLaunchURLParams
```

```objc
@interface MTRContentLauncherClusterLaunchURLParams : NSObject
```

## Topics

### Instance Properties
- [var brandingInformation: MTRContentLauncherClusterBrandingInformationStruct?](./mtrcontentlauncherclusterlaunchurlparams/brandinginformation.md)
- [var contentURL: String](./mtrcontentlauncherclusterlaunchurlparams/contenturl.md)
- [var displayString: String?](./mtrcontentlauncherclusterlaunchurlparams/displaystring.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcontentlauncherclusterlaunchurlparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcontentlauncherclusterlaunchurlparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcontentlauncherclusterlaunchurlparams)*