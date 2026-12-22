# scattering(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Creates a new audio material with the provided scattering data.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
func scattering(_ data: Audio.Scattering) -> Audio.Material
```

## Discussion

Example usage:

```
let material: Audio.Material = .wood.scattering([500: 0.3, 1000: 0.4, 4000: 0.5])
```

## See Also

### Adjusting acoustic properties
- [func scalingAbsorption(by: (Float) -> Float) -> Audio.Material](./scalingabsorption%28by%29.md)
  Scale the absorption data by a frequency-dependent scalar value between -1 and 1.
- [func scalingScattering(by: (Float) -> Float) -> Audio.Material](./scalingscattering%28by%29.md)
  Scale the scattering data by a frequency-dependent scalar value between -1 and 1.
- [func absorption(Audio.Absorption) -> Audio.Material](./absorption%28_%29.md)
  Creates a new audio material with the provided absorption data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audio/material/scattering(_:))*