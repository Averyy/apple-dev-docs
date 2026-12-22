# preset(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Type Method

Returns a reverb instance that you can set on a reverb component.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
static func preset(_ preset: Reverb.Preset) -> Reverb
```

## Return Value

Reverb that can be set on a [`ReverbComponent`](../reverbcomponent.md).

## Parameters

- `preset`: A reverberation preset.

## See Also

### Using preset reverbs
- [static let anechoic: Reverb](./anechoic.md)
  A reverb instance that applies no reverberation to spatial audio sources.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/reverb/preset(_:))*