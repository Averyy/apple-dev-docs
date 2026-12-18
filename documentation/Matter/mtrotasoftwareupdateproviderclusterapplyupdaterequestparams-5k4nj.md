# MTROtaSoftwareUpdateProviderClusterApplyUpdateRequestParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Apply Update Request command in the OTA Software Update Provider cluster, which asks how to handle a downloaded image.

**Availability**:
- iOS 16.1+ - Deprecated in 16.4
- iPadOS 16.1+ - Deprecated in 16.4
- Mac Catalyst 16.1+ - Deprecated in 16.4
- macOS 13.0+ - Deprecated in 13.3
- tvOS 16.1+ - Deprecated in 16.4
- visionOS 1.0+ - Deprecated in 1.0
- watchOS 9.1+ - Deprecated in 9.4

> **Deprecated**: Please use MTROTASoftwareUpdateProviderClusterApplyUpdateRequestParams

## Declaration

```swift
class MTROtaSoftwareUpdateProviderClusterApplyUpdateRequestParams
```

```objc
@interface MTROtaSoftwareUpdateProviderClusterApplyUpdateRequestParams : MTROTASoftwareUpdateProviderClusterApplyUpdateRequestParams
```

## Topics

### Instance Properties
- [var newVersion: NSNumber](./mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-5k4nj/newversion.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-5k4nj/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-5k4nj/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var updateToken: Data](./mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-5k4nj/updatetoken.md)
- [var newVersion: NSNumber](./mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-1mlcr/newversion.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-1mlcr/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-1mlcr/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var updateToken: Data](./mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-1mlcr/updatetoken.md)

## Relationships

### Inherits From
- [MTROTASoftwareUpdateProviderClusterApplyUpdateRequestParams](./mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-1mlcr.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-5k4nj)*