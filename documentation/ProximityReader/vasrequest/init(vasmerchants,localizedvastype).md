# init(vasMerchants:localizedVASType:)

**Framework**: Proximity Reader  
**Kind**: init  
**Role**: Initializer

Creates a request to read loyalty card service information.

**Availability**:
- iOS 15.4+
- iPadOS 15.4+
- Mac Catalyst 17.0+

## Declaration

```swift
init(vasMerchants: [VASRequest.Merchant] = [], localizedVASType: String = "")
```

## Parameters

- `vasMerchants`: The merchants associated with the requested loyalty program.
- `localizedVASType`: The localized name of the loyalty program.


---

*[View on Apple Developer](https://developer.apple.com/documentation/proximityreader/vasrequest/init(vasmerchants:localizedvastype:))*