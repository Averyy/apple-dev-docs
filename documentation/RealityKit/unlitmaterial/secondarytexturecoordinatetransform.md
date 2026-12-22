# secondaryTextureCoordinateTransform

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

A two-dimensional transformation to apply to the entity’s secondary texture coordinates.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
var secondaryTextureCoordinateTransform: UnlitMaterial.TextureCoordinateTransform { get set }
```

## Discussion

This property transforms the secondary set. To transform the primary UV coordinates in a material, see [`textureCoordinateTransform`](./texturecoordinatetransform-swift.property.md).

## See Also

### Modifying texture coordinates
- [var textureCoordinateTransform: UnlitMaterial.TextureCoordinateTransform](./texturecoordinatetransform-swift.property.md)
  A two-dimensional transformation to apply to the entity’s primary texture coordinates.
- [UnlitMaterial.TextureCoordinateTransform](./texturecoordinatetransform-swift.typealias.md)
  An alias for the texture coordinate transform that’s appropriate for this material class.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/unlitmaterial/secondarytexturecoordinatetransform)*