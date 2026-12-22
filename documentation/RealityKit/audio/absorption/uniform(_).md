# uniform(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Type Method

Creates an absorption data set with the coefficient applied uniformly for every frequency.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
static func uniform(_ coefficient: Float) -> Audio.Absorption
```

## Parameters

- `coefficient`: The absorption coefficient to apply across all frequency bands.

## See Also

### Creating an absorption value
- [init(_:)](./init%28_%29.md)
  Creates an absorption data set from a sequence of pairs of center frequency and Sabine absorption coefficient.
- [init(dictionaryLiteral: (Float, Float)...)](./init%28dictionaryliteral%29.md)
  Creates an absorption data set from a sequence of pairs of center frequency and Sabine absorption coefficient.
- [static let `default`: Audio.Absorption](./default.md)
  The default set of absorption data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audio/absorption/uniform(_:))*