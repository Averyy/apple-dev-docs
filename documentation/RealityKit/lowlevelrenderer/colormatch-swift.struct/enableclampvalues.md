# enableClampValues

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

A Boolean value that indicates whether output values are clamped to `[0, 1]` after gamut conversion.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var enableClampValues: Bool { get set }
```

## Discussion

Set this to `true` when the output texture uses a non-extended pixel format.

## See Also

### Configuring color matching
- [var colorGamutConversion: simd_half3x3](./colorgamutconversion.md)
  A 3×3 half-precision matrix that converts RGB values from the renderer’s working color space to the output display’s color space.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/colormatch-swift.struct/enableclampvalues)*