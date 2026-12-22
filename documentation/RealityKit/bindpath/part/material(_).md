# BindPath.Part.material(_:)

**Framework**: RealityKit  
**Kind**: case  
**Role**: Case

A path component to animate a material property.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 1.0+

## Declaration

```swift
case material(Int)
```

## Discussion

This path component indicates that another component follows, which either contains or identifies the material property that animates.

## See Also

### Animating entity appearance
- [BindPath.Part.billboardBlendFactor](./billboardblendfactor.md)
- [BindPath.Part.opacity](./opacity.md)
  An path component to animate an opacity. Requires that the entity has an OpacityComponent
- [BindPath.Part.materialParameter(_:)](./materialparameter%28_%29.md)
  A path component to name a material parameter to animate


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/bindpath/part/material(_:))*