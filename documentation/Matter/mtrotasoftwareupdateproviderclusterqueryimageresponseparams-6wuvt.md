# MTROTASoftwareUpdateProviderClusterQueryImageResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Query Image command in the OTA Software Update Provider cluster returns, with an update status and image details.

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
class MTROTASoftwareUpdateProviderClusterQueryImageResponseParams
```

```objc
@interface MTROTASoftwareUpdateProviderClusterQueryImageResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var delayedActionTime: NSNumber?](./mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt/delayedactiontime.md)
- [var imageURI: String?](./mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt/imageuri.md)
- [var metadataForRequestor: Data?](./mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt/metadataforrequestor.md)
- [var softwareVersion: NSNumber?](./mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt/softwareversion.md)
- [var softwareVersionString: String?](./mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt/softwareversionstring.md)
- [var status: NSNumber](./mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt/status.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var updateToken: Data?](./mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt/updatetoken.md)
- [var userConsentNeeded: NSNumber?](./mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt/userconsentneeded.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Inherited By
- [MTROtaSoftwareUpdateProviderClusterQueryImageResponseParams](./mtrotasoftwareupdateproviderclusterqueryimageresponseparams-48oao.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt)*