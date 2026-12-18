# MTROTASoftwareUpdateProviderClusterNotifyUpdateAppliedParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Notify Update Applied command in the OTA Software Update Provider cluster, which reports that a node applied an update.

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
class MTROTASoftwareUpdateProviderClusterNotifyUpdateAppliedParams
```

```objc
@interface MTROTASoftwareUpdateProviderClusterNotifyUpdateAppliedParams : NSObject
```

## Topics

### Instance Properties
- [var serverSideProcessingTimeout: NSNumber?](./mtrotasoftwareupdateproviderclusternotifyupdateappliedparams-5eau8/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var softwareVersion: NSNumber](./mtrotasoftwareupdateproviderclusternotifyupdateappliedparams-5eau8/softwareversion.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrotasoftwareupdateproviderclusternotifyupdateappliedparams-5eau8/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var updateToken: Data](./mtrotasoftwareupdateproviderclusternotifyupdateappliedparams-5eau8/updatetoken.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Inherited By
- [MTROtaSoftwareUpdateProviderClusterNotifyUpdateAppliedParams](./mtrotasoftwareupdateproviderclusternotifyupdateappliedparams-6s1jv.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotasoftwareupdateproviderclusternotifyupdateappliedparams-5eau8)*