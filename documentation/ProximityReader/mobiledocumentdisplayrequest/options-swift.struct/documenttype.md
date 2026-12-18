# MobileDocumentDisplayRequest.Options.DocumentType

**Framework**: Proximity Reader  
**Kind**: struct  
**Role**: Structure

A type that represents a type of supported mobile document.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+

## Declaration

```swift
struct DocumentType
```

## Topics

### Type Properties
- [static let driversLicense: MobileDocumentDisplayRequest.Options.DocumentType](./documenttype/driverslicense.md)
  A document of type driver’s license.
- [static let photoID: MobileDocumentDisplayRequest.Options.DocumentType](./documenttype/photoid.md)
  A document of type photo ID.
### Type Methods
- [static func nationalIDCard(region: Locale.Region) -> MobileDocumentDisplayRequest.Options.DocumentType](./documenttype/nationalidcard%28region%29.md)
  A document of type national ID card for a given region.

## Relationships

### Conforms To
- [Equatable](../../../Swift/equatable.md)
- [Hashable](../../../Swift/hashable.md)
- [Sendable](../../../Swift/sendable.md)
- [SendableMetatype](../../../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/mobiledocumentdisplayrequest/options-swift.struct/documenttype)*