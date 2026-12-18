# MobileNationalIDCardDisplayRequest

**Framework**: Proximity Reader  
**Kind**: struct  
**Role**: Structure

A mobile national ID card request that retrieves elements from the holder and displays the results onscreen for visual inspection.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+

## Declaration

```swift
struct MobileNationalIDCardDisplayRequest
```

## Topics

### Creating a display request
- [init(region: Locale.Region, elements: [MobileNationalIDCardDisplayRequest.Element], options: MobileNationalIDCardDisplayRequest.Options)](./mobilenationalidcarddisplayrequest/init%28region,elements,options%29.md)
  Creates a new mobile national ID card display request.
### Determining the region availability
- [static func isSupportedRegion(Locale.Region) -> Bool](./mobilenationalidcarddisplayrequest/issupportedregion%28_%29.md)
  Returns a Boolean value that indicates whether you can make a request for the specified region.
### Configuring the request details
- [var region: Locale.Region](./mobilenationalidcarddisplayrequest/region.md)
  The region of the document you’re requesting.
- [var elements: [MobileNationalIDCardDisplayRequest.Element]](./mobilenationalidcarddisplayrequest/elements.md)
  The document elements you’re requesting.
- [MobileNationalIDCardDisplayRequest.Element](./mobilenationalidcarddisplayrequest/element.md)
  A type that represents an element you can request from a mobile national ID card.
- [var options: MobileNationalIDCardDisplayRequest.Options](./mobilenationalidcarddisplayrequest/options-swift.property.md)
  An object that customizes how to perform a display request.
- [MobileNationalIDCardDisplayRequest.Options](./mobilenationalidcarddisplayrequest/options-swift.struct.md)
  An object that customizes how to perform a display request.
### Handling the response
- [MobileNationalIDCardDisplayRequest.Response](./mobilenationalidcarddisplayrequest/response.md)
  A type that contains the response information from a successful mobile national ID card display request.
### Default Implementations
- [MobileDocumentRequest Implementations](./mobilenationalidcarddisplayrequest/mobiledocumentrequest-implementations.md)

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [MobileDocumentRequest](./mobiledocumentrequest.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Requesting a national ID card
- [struct MobileNationalIDCardDataRequest](./mobilenationalidcarddatarequest.md)
  A mobile national ID card request that retrieves elements from the holder and returns the validated document elements.
- [struct MobileNationalIDCardRawDataRequest](./mobilenationalidcardrawdatarequest.md)
  A mobile national ID card request which retrieves elements from the holder and returns the raw response data for processing.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/mobilenationalidcarddisplayrequest)*