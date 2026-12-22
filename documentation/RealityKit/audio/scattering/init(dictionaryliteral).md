# init(dictionaryLiteral:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a scattering data set from a sequence of pairs of center frequency and scattering coefficient.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(dictionaryLiteral elements: (Float, Float)...)
```

## Discussion

The scattering coefficient is a value between zero and one that describes the proportion of incident sound energy that is diffused or redirected by a surface, rather than absorbed.

The values will be interpolated and/or extrapolated to cover the audible frequency range.

```
let data: Audio.Scattering = [500: 0.3, 1000: 0.4, 4000: 0.5]
```

## See Also

### Creating a scattering value
- [static func uniform(Float) -> Audio.Scattering](./uniform%28_%29.md)
  Creates a scattering data set with the coefficient applied uniformly for every frequency.
- [init(_:)](./init%28_%29.md)
  Creates a scattering data set from a sequence of pairs of center frequency and scattering coefficient.
- [static let `default`: Audio.Scattering](./default.md)
  The default set of scattering data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audio/scattering/init(dictionaryliteral:))*