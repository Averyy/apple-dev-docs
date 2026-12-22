# uniform(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Type Method

Creates a scattering data set with the coefficient applied uniformly for every frequency.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
static func uniform(_ coefficient: Float) -> Audio.Scattering
```

## Parameters

- `coefficient`: The scattering coefficient to apply across all frequency bands.

## See Also

### Creating a scattering value
- [init(_:)](./init%28_%29.md)
  Creates a scattering data set from a sequence of pairs of center frequency and scattering coefficient.
- [init(dictionaryLiteral: (Float, Float)...)](./init%28dictionaryliteral%29.md)
  Creates a scattering data set from a sequence of pairs of center frequency and scattering coefficient.
- [static let `default`: Audio.Scattering](./default.md)
  The default set of scattering data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audio/scattering/uniform(_:))*