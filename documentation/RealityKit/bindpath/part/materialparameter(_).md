# BindPath.Part.materialParameter(_:)

**Framework**: RealityKit  
**Kind**: case  
**Role**: Case

A path component to name a material parameter to animate

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 1.0+

## Declaration

```swift
case materialParameter(String)
```

## Discussion

This path component terminates an array of paths, and at the same time specifies the material parameter to be animated

## See Also

### Animating entity appearance
- [BindPath.Part.billboardBlendFactor](./billboardblendfactor.md)
- [BindPath.Part.opacity](./opacity.md)
  An path component to animate an opacity. Requires that the entity has an OpacityComponent
- [BindPath.Part.material(_:)](./material%28_%29.md)
  A path component to animate a material property.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/bindpath/part/materialparameter(_:))*