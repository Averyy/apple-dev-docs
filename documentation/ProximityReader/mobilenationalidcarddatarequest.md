# MobileNationalIDCardDataRequest

**Framework**: Proximity Reader  
**Kind**: struct  
**Role**: Structure

A mobile national ID card request that retrieves elements from the holder and returns the validated document elements.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+

## Declaration

```swift
struct MobileNationalIDCardDataRequest
```

## Topics

### Creating a data request
- [init(region: Locale.Region, retainedElements: [MobileNationalIDCardDataRequest.Element], nonRetainedElements: [MobileNationalIDCardDataRequest.Element])](./mobilenationalidcarddatarequest/init%28region,retainedelements,nonretainedelements%29.md)
  Creates a mobile national ID card data request.
### Determining the region availability
- [static func isSupportedRegion(Locale.Region) -> Bool](./mobilenationalidcarddatarequest/issupportedregion%28_%29.md)
  Returns a Boolean value that indicates whether you can make a request for the specified region.
### Configuring the request details
- [var region: Locale.Region](./mobilenationalidcarddatarequest/region.md)
  The region of the document you’re requesting.
- [var retainedElements: [MobileNationalIDCardDataRequest.Element]](./mobilenationalidcarddatarequest/retainedelements.md)
  The document elements you’re requesting and intend to retain for an indefinite period of time.
- [var nonRetainedElements: [MobileNationalIDCardDataRequest.Element]](./mobilenationalidcarddatarequest/nonretainedelements.md)
  The document elements you’re requesting and intend to retain no longer than necessary to process the result in realtime.
- [MobileNationalIDCardDataRequest.Element](./mobilenationalidcarddatarequest/element.md)
  A type that represents an element you can request from a mobile national ID card.
### Handling the Response
- [MobileNationalIDCardDataRequest.Response](./mobilenationalidcarddatarequest/response.md)
  A type that contains the response information from a successful mobile national ID card data request.
### Default Implementations
- [MobileDocumentRequest Implementations](./mobilenationalidcarddatarequest/mobiledocumentrequest-implementations.md)

## Relationships

### Conforms To
- [Copyable](../Swift/copyable.md)
- [Equatable](../Swift/equatable.md)
- [Escapable](../Swift/escapable.md)
- [Hashable](../Swift/hashable.md)
- [MobileDocumentDataRequest](./mobiledocumentdatarequest.md)
- [MobileDocumentRequest](./mobiledocumentrequest.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Requesting a national ID card
- [struct MobileNationalIDCardDisplayRequest](./mobilenationalidcarddisplayrequest.md)
  A mobile national ID card request that retrieves elements from the holder and displays the results onscreen for visual inspection.
- [struct MobileNationalIDCardRawDataRequest](./mobilenationalidcardrawdatarequest.md)
  A mobile national ID card request which retrieves elements from the holder and returns the raw response data for processing.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/mobilenationalidcarddatarequest)*