# MobileDocumentAnyOfDataRequest

**Framework**: Proximity Reader  
**Kind**: struct  
**Role**: Structure

A type that describes a data request for any mobile document from a group of requests.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+

## Declaration

```swift
struct MobileDocumentAnyOfDataRequest
```

## Topics

### Initializing a request
- [init()](./mobiledocumentanyofdatarequest/init%28%29.md)
  Returns a composite mobile document data request.
### Handling the response
- [MobileDocumentAnyOfDataRequest.Response](./mobiledocumentanyofdatarequest/response.md)
  A type that contains the response information from a successful data request.
### Instance Methods
- [func addRequest(any MobileDocumentDataRequest)](./mobiledocumentanyofdatarequest/addrequest%28_%29.md)
  Adds the request as a candidate of this composite request.
### Default Implementations
- [MobileDocumentRequest Implementations](./mobiledocumentanyofdatarequest/mobiledocumentrequest-implementations.md)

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
- [struct MobileDocumentAnyOfRawDataRequest](./mobiledocumentanyofrawdatarequest.md)
  A type that describes a raw data request for any mobile document from a group of requests.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/mobiledocumentanyofdatarequest)*