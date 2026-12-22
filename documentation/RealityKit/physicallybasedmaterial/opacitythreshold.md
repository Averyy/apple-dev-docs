# opacityThreshold

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

A threshold below which RealityKit ignores opacity.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 26.0+
- visionOS

## Declaration

```swift
var opacityThreshold: Float? { get set }
```

## Mentions

- [Applying realistic material and lighting effects to entities](../applying-realistic-material-and-lighting-effects-to-entities.md)

## Discussion

When `opacityThreshold` is set, RealityKit discards pixels with opacity values less than the `opacityThreshold`, and renders opacity values greater than or equal to `opacityThreshold` fully opaque.

> **Note**: When the `opacityThreshold` property is set, the blend mode of the [`blending`](./blending-swift.property.md) property is ignored and the renderer applies the masking behavior.

## See Also

### Configuring transparency and highlights
- [var blending: PhysicallyBasedMaterial.Blending](./blending-swift.property.md)
  The transparency of an entity.
- [PhysicallyBasedMaterial.Blending](./blending-swift.enum.md)
  The object that defines the transparency of an entity.
- [PhysicallyBasedMaterial.Opacity](./opacity.md)
  An object that defines the opacity of an entity.
- [PhysicallyBasedMaterial.SheenColor](./sheencolor.md)
  An object that defines the color of an entity’s sheen.
- [var sheen: PhysicallyBasedMaterial.SheenColor?](./sheen.md)
  The intensity of an entity’s sheen.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/physicallybasedmaterial/opacitythreshold)*