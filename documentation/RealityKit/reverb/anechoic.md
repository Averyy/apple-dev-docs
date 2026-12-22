# anechoic

**Framework**: RealityKit  
**Kind**: property  
**Role**: Type Property

A reverb instance that applies no reverberation to spatial audio sources.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
static let anechoic: Reverb
```

## Discussion

> ⚠️ **Warning**: [`anechoic`](./anechoic.md) will cause spatial audio sources to lose externalization, or the sense that an audio source is in a person’s space. Only use this case when when the immersive environment is abstract or otherwise unrealistic.

## See Also

### Using preset reverbs
- [static func preset(Reverb.Preset) -> Reverb](./preset%28_%29.md)
  Returns a reverb instance that you can set on a reverb component.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/reverb/anechoic)*