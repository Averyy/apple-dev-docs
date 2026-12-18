# nationalIDCardData(region:retaining:notRetaining:)

**Framework**: Proximity Reader  
**Kind**: method  
**Role**: Type Method

A request which retrieves elements from the holder and returns the validated document elements.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+

## Declaration

```swift
static func nationalIDCardData(region: Locale.Region, retaining retainedElements: [MobileNationalIDCardDataRequest.Element] = [], notRetaining nonRetainedElements: [MobileNationalIDCardDataRequest.Element] = []) -> Self
```

Available when `Self` is `MobileNationalIDCardDataRequest`.

## See Also

### National ID card license data request
- [struct MobileNationalIDCardDataRequest](../mobilenationalidcarddatarequest.md)
  A mobile national ID card request that retrieves elements from the holder and returns the validated document elements.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/mobiledocumentrequest/nationalidcarddata(region:retaining:notretaining:))*