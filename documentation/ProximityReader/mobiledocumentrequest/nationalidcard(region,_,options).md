# nationalIDCard(region:_:options:)

**Framework**: Proximity Reader  
**Kind**: method  
**Role**: Type Method

A request that displays national ID card elements onscreen.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+

## Declaration

```swift
static func nationalIDCard(region: Locale.Region, _ elements: [MobileNationalIDCardDisplayRequest.Element], options: MobileNationalIDCardDisplayRequest.Options = .init()) -> Self
```

Available when `Self` is `MobileNationalIDCardDisplayRequest`.

## See Also

### National ID card display request
- [struct MobileNationalIDCardDisplayRequest](../mobilenationalidcarddisplayrequest.md)
  A mobile national ID card request that retrieves elements from the holder and displays the results onscreen for visual inspection.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/mobiledocumentrequest/nationalidcard(region:_:options:))*