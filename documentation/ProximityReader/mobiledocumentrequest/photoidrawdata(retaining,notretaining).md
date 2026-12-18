# photoIDRawData(retaining:notRetaining:)

**Framework**: Proximity Reader  
**Kind**: method  
**Role**: Type Method

A request which retrieves photo ID elements from the holder and returns the raw response data for processing.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+

## Declaration

```swift
static func photoIDRawData(retaining retainedElements: [MobilePhotoIDRawDataRequest.Element], notRetaining nonRetainedElements: [MobilePhotoIDRawDataRequest.Element]) -> Self
```

Available when `Self` is `MobilePhotoIDRawDataRequest`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/mobiledocumentrequest/photoidrawdata(retaining:notretaining:))*