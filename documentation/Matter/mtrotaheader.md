# MTROTAHeader

**Framework**: Matter  
**Kind**: class  
**Role**: Class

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
class MTROTAHeader
```

```objc
@interface MTROTAHeader : NSObject
```

## Topics

### Initializers
- [init(data: Data)](./mtrotaheader/init%28data%29.md)
### Instance Properties
- [var imageDigest: Data](./mtrotaheader/imagedigest.md)
  A digest of the payload that follows the header.  Can be used to verify that the payload is not truncated or corrupted.
- [var imageDigestType: MTROTAImageDigestType](./mtrotaheader/imagedigesttype.md)
  The specific algorithm that was used to compute imageDigest.
- [var maxApplicableVersion: NSNumber?](./mtrotaheader/maxapplicableversion.md)
- [var minApplicableVersion: NSNumber?](./mtrotaheader/minapplicableversion.md)
- [var payloadSize: NSNumber](./mtrotaheader/payloadsize.md)
  The size of the actual image payload, which follows the header in the OTA file.
- [var productID: NSNumber](./mtrotaheader/productid.md)
- [var releaseNotesURL: String?](./mtrotaheader/releasenotesurl.md)
  If not nil a URL pointing to release notes for the software update represented by the image.
- [var softwareVersion: NSNumber](./mtrotaheader/softwareversion.md)
- [var softwareVersionString: String](./mtrotaheader/softwareversionstring.md)
  Human-readable version of softwareVersion.  This must not be used for deciding which versions are newer or older; use softwareVersion for that.
- [var vendorID: NSNumber](./mtrotaheader/vendorid.md)
  The identifier of the vendor whose product this image is meant for.

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotaheader)*