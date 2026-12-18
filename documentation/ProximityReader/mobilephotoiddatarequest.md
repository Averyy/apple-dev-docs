# MobilePhotoIDDataRequest

**Framework**: Proximity Reader  
**Kind**: struct  
**Role**: Structure

A photo ID request that retrieves elements from the holder and returns the validated document elements.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+

## Declaration

```swift
struct MobilePhotoIDDataRequest
```

## Topics

### Creating a data request
- [init(retainedElements: [MobilePhotoIDDataRequest.Element], nonRetainedElements: [MobilePhotoIDDataRequest.Element])](./mobilephotoiddatarequest/init%28retainedelements,nonretainedelements%29.md)
  Returns a photo ID data request.
- [MobilePhotoIDDataRequest.Element](./mobilephotoiddatarequest/element.md)
  A type that represents an element you can request from a photo ID.
- [var nonRetainedElements: [MobilePhotoIDDataRequest.Element]](./mobilephotoiddatarequest/nonretainedelements.md)
  The document elements you’re requesting and intend to retain no longer than necessary to process the result in realtime.
- [var retainedElements: [MobilePhotoIDDataRequest.Element]](./mobilephotoiddatarequest/retainedelements.md)
  The document elements you’re requesting and intend to retain for an indefinite period of time.
### Handling the response
- [MobilePhotoIDDataRequest.Response](./mobilephotoiddatarequest/response.md)
  A type that contains the response information from a successful photo ID data request.
### Default Implementations
- [MobileDocumentRequest Implementations](./mobilephotoiddatarequest/mobiledocumentrequest-implementations.md)

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [MobileDocumentDataRequest](./mobiledocumentdatarequest.md)
- [MobileDocumentRequest](./mobiledocumentrequest.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Requesting a photo ID
- [struct MobilePhotoIDRawDataRequest](./mobilephotoidrawdatarequest.md)
  A photo ID request which retrieves elements from the holder and returns the raw response data for processing.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/mobilephotoiddatarequest)*