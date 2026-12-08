# kVTDecompressionPropertyKey_EnableStrictBitstreamValidation

**Framework**: Video Toolbox  
**Kind**: var  
**Role**: Global Variable

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+

## Declaration

```swift
let kVTDecompressionPropertyKey_EnableStrictBitstreamValidation: CFString
```

```c
extern CFStringRef const kVTDecompressionPropertyKey_EnableStrictBitstreamValidation;
```

## Discussion

This property requests that the decoder enable stricter bitstream validation.

Setting this property to kCFBooleanTrue will request that the decoder enable additional strict bitstream conformance validation, returning an error when non-compliance is detected.  Enabling this property may cause some samples which previously played without visible issues to instead return an error on decode.

```
When an error is encountered, kVTVideoDecoderBadDataErr will be returned as the status
passed to the output callback or output handler.
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/videotoolbox/kvtdecompressionpropertykey_enablestrictbitstreamvalidation)*