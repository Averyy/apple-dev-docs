# init(_:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates an absorption data set from a sequence of pairs of center frequency and Sabine absorption coefficient.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(_ coefficientByFrequency: [Float : Float])
```

**Other overloads**:

```swift
init(_ coefficients: [Float])
```

## Discussion

The Sabine absorption coefficient is a value between zero and one that describes the proportion of incident sound energy a surface absorbs.

The values will be interpolated and/or extrapolated to cover the audible frequency range.

```
let data = Audio.Absorption([500: 0.3, 1000: 0.4, 4000: 0.5])
```

## See Also

### Creating an absorption value
- [static func uniform(Float) -> Audio.Absorption](./uniform%28_%29.md)
  Creates an absorption data set with the coefficient applied uniformly for every frequency.
- [init(dictionaryLiteral: (Float, Float)...)](./init%28dictionaryliteral%29.md)
  Creates an absorption data set from a sequence of pairs of center frequency and Sabine absorption coefficient.
- [static let `default`: Audio.Absorption](./default.md)
  The default set of absorption data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audio/absorption/init(_:))*