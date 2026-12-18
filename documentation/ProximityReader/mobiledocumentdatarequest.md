# MobileDocumentDataRequest

**Framework**: Proximity Reader  
**Kind**: protocol  
**Role**: Protocol

A type that represents a mobile document data request.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+

## Declaration

```swift
protocol MobileDocumentDataRequest : MobileDocumentRequest
```

## Topics

### Handling the response
- [protocol MobileDocumentDataResponse](./mobiledocumentdataresponse.md)
  A type that represents a mobile document data response.

## Relationships

### Inherits From
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [MobileDocumentRequest](./mobiledocumentrequest.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)
### Conforming Types
- [MobileDriversLicenseDataRequest](./mobiledriverslicensedatarequest.md)
- [MobileNationalIDCardDataRequest](./mobilenationalidcarddatarequest.md)
- [MobilePhotoIDDataRequest](./mobilephotoiddatarequest.md)

## See Also

### Requesting any document type
- [protocol MobileDocumentRequest](./mobiledocumentrequest.md)
  A type that represents a mobile document request.
- [struct MobileDocumentDisplayRequest](./mobiledocumentdisplayrequest.md)
  A mobile document request that retrieves elements from the holder and displays the results onscreen for visual inspection.
- [protocol MobileDocumentRawDataRequest](./mobiledocumentrawdatarequest.md)
  A type that represents a mobile document raw data request.
- [struct MobileDocumentAnyOfDataRequest](./mobiledocumentanyofdatarequest.md)
  A type that describes a data request for any mobile document from a group of requests.
- [struct MobileDocumentAnyOfRawDataRequest](./mobiledocumentanyofrawdatarequest.md)
  A type that describes a raw data request for any mobile document from a group of requests.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/mobiledocumentdatarequest)*