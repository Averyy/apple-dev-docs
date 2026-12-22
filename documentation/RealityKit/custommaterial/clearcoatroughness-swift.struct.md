# CustomMaterial.ClearcoatRoughness

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

An object that defines the degree to which an entity’s clear, shiny coating scatters light to create soft highlights.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 26.0+

## Declaration

```swift
struct ClearcoatRoughness
```

## Overview

An entity in RealityKit can display a clearcoat, which is a separate layer of transparent specular highlights used to simulate a clear coating, like on a car or the surface of lacquered objects. Use this object to specify a clearcoat roughness value and indicate how much the clearcoat scatters light that bounces off of it, which softens and disperses the highlights.

For information, see [`clearcoatRoughness`](./clearcoatroughness-swift.property.md).

## Topics

### Creating a clearcoat roughness object
- [init(floatLiteral: Float)](./clearcoatroughness-swift.struct/init%28floatliteral%29.md)
  Creates a clearcoat object using a single value.
- [init(scale: Float, texture: CustomMaterial.Texture?)](./clearcoatroughness-swift.struct/init%28scale,texture%29.md)
  Creates a clearcoat object using a single value or a texture.
- [init(PhysicallyBasedMaterial.ClearcoatRoughness)](./clearcoatroughness-swift.struct/init%28_%29.md)
  Creates a custom clearcoat object from a physically based material’s clearcoat property.
### Accessing clearcoat roughness values
- [var scale: Float](./clearcoatroughness-swift.struct/scale.md)
  The clearcoat intensity specified as a single value.
- [var texture: CustomMaterial.Texture?](./clearcoatroughness-swift.struct/texture.md)
  The clearcoat intensity specified using a UV-mapped image.

## Relationships

### Conforms To
- [ExpressibleByFloatLiteral](../../Swift/expressiblebyfloatliteral.md)

## See Also

### Describing material properties
- [CustomMaterial.BaseColor](./basecolor-swift.struct.md)
  An object that defines an entity’s base color.
- [CustomMaterial.Roughness](./roughness-swift.struct.md)
  An object that defines how the surface of an entity scatters the light it reflects.
- [CustomMaterial.Metallic](./metallic-swift.struct.md)
  An object that defines an entity’s reflectiveness.
- [CustomMaterial.Normal](./normal-swift.struct.md)
  An object that stores fine surface details for an entity in an image texture.
- [CustomMaterial.EmissiveColor](./emissivecolor-swift.struct.md)
  An object that defines the color of the light an entity emits.
- [CustomMaterial.AmbientOcclusion](./ambientocclusion-swift.struct.md)
  An object that defines an entity’s exposure to ambient light.
- [CustomMaterial.Specular](./specular-swift.struct.md)
  An object that defines the specular highlights of an entity.
- [CustomMaterial.Clearcoat](./clearcoat-swift.struct.md)
  An object that defines the intensity of an entity’s clear, shiny coating.
- [CustomMaterial.ClearcoatNormal](./clearcoatnormal-swift.struct.md)
  An object that defines the clearcoat normal map texture.
- [CustomMaterial.Custom](./custom-swift.struct.md)
  An object that defines the custom properties for the material.
- [CustomMaterial.CustomMaterialTexture](./custommaterialtexture.md)
  A texture object that you use to create custom materials.
- [CustomMaterial.Texture](./texture.md)
  The object type that custom materials use to hold texture properties.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/custommaterial/clearcoatroughness-swift.struct)*