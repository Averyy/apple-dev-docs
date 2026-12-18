# MTROtaSoftwareUpdateRequestorClusterAnnounceOtaProviderParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Announce OTA Provider command in the OTA Software Update Requestor cluster, which announces the presence of an OTA Provider.

**Availability**:
- iOS 16.1+ - Deprecated in 16.4
- iPadOS 16.1+ - Deprecated in 16.4
- Mac Catalyst 16.1+ - Deprecated in 16.4
- macOS 13.0+ - Deprecated in 13.3
- tvOS 16.1+ - Deprecated in 16.4
- visionOS 1.0+ - Deprecated in 1.0
- watchOS 9.1+ - Deprecated in 9.4

> **Deprecated**: Please use MTROTASoftwareUpdateRequestorClusterAnnounceOTAProviderParams

## Declaration

```swift
class MTROtaSoftwareUpdateRequestorClusterAnnounceOtaProviderParams
```

```objc
@interface MTROtaSoftwareUpdateRequestorClusterAnnounceOtaProviderParams : MTROTASoftwareUpdateRequestorClusterAnnounceOTAProviderParams
```

## Topics

### Instance Properties
- [var announcementReason: NSNumber](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-1ucwe/announcementreason.md)
- [var endpoint: NSNumber](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-1ucwe/endpoint.md)
- [var metadataForNode: Data?](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-1ucwe/metadatafornode.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-1ucwe/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-1ucwe/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

## Relationships

### Inherits From
- [MTROTASoftwareUpdateRequestorClusterAnnounceOTAProviderParams](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-8dobu.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-1ucwe)*