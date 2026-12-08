# countryCode

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The country code to provide to the device during commissioning.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 17.0+
- macOS 14.0+
- tvOS 17.0+
- visionOS 1.0+
- watchOS 10.0+

## Declaration

```swift
var countryCode: String? { get set }
```

```objc
@property (nonatomic, copy, nullable) NSString * countryCode;
```

## Discussion

If not nil, this must be a 2-character ISO 3166-1 country code, which the device can use to decide on things like radio communications bands.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcommissioningparameters/countrycode)*