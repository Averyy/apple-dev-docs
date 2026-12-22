# anisotropyAngle

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The angle at which the anisotropic direction of the material is oriented, influencing the reflection and appearance of surface highlights.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 26.0+
- visionOS

## Declaration

```swift
var anisotropyAngle: PhysicallyBasedMaterial.AnisotropyAngle { get set }
```

## Mentions

- [Applying realistic material and lighting effects to entities](../applying-realistic-material-and-lighting-effects-to-entities.md)

## Discussion

This property controls the scattering angle for anisotropic objects. If [`anisotropyLevel`](./anisotropylevel-swift.property.md) is `0.0`, this property has no effect. This property takes a value between `0.0 `and `1.0` or a UV-mapped grayscale image specifying angles for different parts of the entity.` A` value of black (`0.0)` means a rotation of 0° and a value of white (`1.0)` indicates a rotation of 360°. To determine the [`anisotropyAngle`](./anisotropyangle-swift.property.md) value from an angle, divide the desired angle in degrees by `360.0` or the desired angle in radians by pi times 2.

```swift
let angleDegrees = Float(125.0)
let anisotropyAngleFromDegrees = angleDegrees / 360.0

let angleRadians = Float(2.181662) let anisotropyAngleFromRadians =
angleRadians / (Float.pi * Float(2.0))
```

The following example shows how to specify `anisotropyAngle` using single values for the entire material:

```swift
material.anisotropyAngle = .AnisotropyAngle(floatLiteral: 0.25)
```

This example shows how to specify anisotropy using a UV-mapped image texture for [`anisotropyLevel`](./anisotropylevel-swift.property.md) and a separate image for [`anisotropyAngle`](./anisotropyangle-swift.property.md):

```swift
if let anisoLevelResource = try? TextureResource.load(named:
"entity_aniso_level") {
    let anisoLevelMap = MaterialParameters.Texture(sheenResource)
    material.anisotropyLevel = .init(texture: anisoLevelMap)
}
if let anisoAngleResource = try? TextureResource.load(named:
"entity_aniso_angle") {
    let anisoAngleMap = MaterialParameters.Texture(anisoAngleResource)
    material.anisotropyAngle = .init(texture: anisoAngleMap)
}
```

## See Also

### Adding anisotropy
- [var anisotropyLevel: PhysicallyBasedMaterial.AnisotropyLevel](./anisotropylevel-swift.property.md)
  The degree to which an entity reflects light to create stretched or oblong highlights.
- [PhysicallyBasedMaterial.AnisotropyLevel](./anisotropylevel-swift.struct.md)
  An object that defines the degree to which an entity reflects light to create stretched or oblong highlights.
- [PhysicallyBasedMaterial.AnisotropyAngle](./anisotropyangle-swift.struct.md)
  An object used to define a material’s anisotropy angle.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/physicallybasedmaterial/anisotropyangle-swift.property)*