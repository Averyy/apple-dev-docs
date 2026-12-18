# MTROTASoftwareUpdateRequestorClusterAnnounceOTAProviderParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Announce OTA Provider command in the OTA Software Update Requestor cluster, which announces the presence of an OTA Provider.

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
class MTROTASoftwareUpdateRequestorClusterAnnounceOTAProviderParams
```

```objc
@interface MTROTASoftwareUpdateRequestorClusterAnnounceOTAProviderParams : NSObject
```

## Topics

### Instance Properties
- [var announcementReason: NSNumber](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-8dobu/announcementreason.md)
- [var endpoint: NSNumber](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-8dobu/endpoint.md)
- [var metadataForNode: Data?](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-8dobu/metadatafornode.md)
- [var providerNodeID: NSNumber](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-8dobu/providernodeid-7l401.md)
- [var providerNodeId: NSNumber](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-8dobu/providernodeid-7l40x.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-8dobu/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-8dobu/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var vendorID: NSNumber](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-8dobu/vendorid-4g13v.md)
- [var vendorId: NSNumber](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-8dobu/vendorid-4g14r.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Inherited By
- [MTROtaSoftwareUpdateRequestorClusterAnnounceOtaProviderParams](./mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-1ucwe.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-8dobu)*