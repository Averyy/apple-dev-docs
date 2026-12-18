# MobileDocumentAnyOfRawDataRequest

**Framework**: Proximity Reader  
**Kind**: struct  
**Role**: Structure

A type that describes a raw data request for any mobile document from a group of requests.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+

## Declaration

```swift
struct MobileDocumentAnyOfRawDataRequest
```

## Topics

### Initializing a raw data request
- [init()](./mobiledocumentanyofrawdatarequest/init%28%29.md)
  Returns a composite mobile document raw data request.
- [func addRequest(any MobileDocumentRawDataRequest)](./mobiledocumentanyofrawdatarequest/addrequest%28_%29.md)
  Adds the request as a candidate of this composite request.
### Handling the response
- [MobileDocumentAnyOfRawDataRequest.Response](./mobiledocumentanyofrawdatarequest/response.md)
  A type that contains the response information from a successful raw data request.
### Default Implementations
- [MobileDocumentRequest Implementations](./mobiledocumentanyofrawdatarequest/mobiledocumentrequest-implementations.md)

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [MobileDocumentRequest](./mobiledocumentrequest.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Requesting any document type
- [protocol MobileDocumentRequest](./mobiledocumentrequest.md)
  A type that represents a mobile document request.
- [struct MobileDocumentDisplayRequest](./mobiledocumentdisplayrequest.md)
  A mobile document request that retrieves elements from the holder and displays the results onscreen for visual inspection.
- [protocol MobileDocumentDataRequest](./mobiledocumentdatarequest.md)
  A type that represents a mobile document data request.
- [protocol MobileDocumentRawDataRequest](./mobiledocumentrawdatarequest.md)
  A type that represents a mobile document raw data request.
- [struct MobileDocumentAnyOfDataRequest](./mobiledocumentanyofdatarequest.md)
  A type that describes a data request for any mobile document from a group of requests.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/mobiledocumentanyofrawdatarequest)*