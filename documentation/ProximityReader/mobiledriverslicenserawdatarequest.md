# MobileDriversLicenseRawDataRequest

**Framework**: Proximity Reader  
**Kind**: struct  
**Role**: Structure

A mobile driver’s license request which retrieves elements from the holder and returns the raw response data for processing.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 17.0+

## Declaration

```swift
struct MobileDriversLicenseRawDataRequest
```

## Topics

### Creating a raw data request
- [init(retainedElements: [MobileDriversLicenseRawDataRequest.Element], nonRetainedElements: [MobileDriversLicenseRawDataRequest.Element])](./mobiledriverslicenserawdatarequest/init%28retainedelements,nonretainedelements%29.md)
  Returns a mobile driver’s license raw data request.
- [var retainedElements: [MobileDriversLicenseRawDataRequest.Element]](./mobiledriverslicenserawdatarequest/retainedelements.md)
  The document elements you’re requesting and intend to retain for an indefinite period of time.
- [var nonRetainedElements: [MobileDriversLicenseRawDataRequest.Element]](./mobiledriverslicenserawdatarequest/nonretainedelements.md)
  The document elements you’re requesting and intend to retain no longer than is necessary to process the result in realtime.
- [MobileDriversLicenseRawDataRequest.Element](./mobiledriverslicenserawdatarequest/element.md)
  A type representing an element that you can request from a mobile driver’s license.
### Handling the response
- [MobileDriversLicenseRawDataRequest.Response](./mobiledriverslicenserawdatarequest/response.md)
  A type that contains the response information from a successful mobile driver’s license raw data request.
### Initializers
- [init(retainedElements: [MobileDriversLicenseRawDataRequest.Element], nonRetainedElements: [MobileDriversLicenseRawDataRequest.Element], issuerIdentifiers: [Data])](./mobiledriverslicenserawdatarequest/init%28retainedelements,nonretainedelements,issueridentifiers%29.md)
  Returns a mobile driver’s license raw data request with issuer identifiers.
### Instance Properties
- [var issuerIdentifiers: [Data]](./mobiledriverslicenserawdatarequest/issueridentifiers.md)
  The subject key identifiers of the issuers trusted by the reader.
### Default Implementations
- [MobileDocumentRequest Implementations](./mobiledriverslicenserawdatarequest/mobiledocumentrequest-implementations.md)

## Relationships

### Conforms To
- [Copyable](../Swift/copyable.md)
- [Equatable](../Swift/equatable.md)
- [Escapable](../Swift/escapable.md)
- [Hashable](../Swift/hashable.md)
- [MobileDocumentRawDataRequest](./mobiledocumentrawdatarequest.md)
- [MobileDocumentRequest](./mobiledocumentrequest.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Requesting a driver’s license
- [struct MobileDriversLicenseDisplayRequest](./mobiledriverslicensedisplayrequest.md)
  A mobile driver’s license request that retrieves elements from the holder and displays the results onscreen for visual inspection.
- [struct MobileDriversLicenseDataRequest](./mobiledriverslicensedatarequest.md)
  A mobile driver’s license request that retrieves elements from the holder and returns the validated document elements.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/mobiledriverslicenserawdatarequest)*