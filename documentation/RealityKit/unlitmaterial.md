# UnlitMaterial

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

A material that doesn’t respond to lights in the scene.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 26.0+
- visionOS

## Declaration

```swift
struct UnlitMaterial
```

## Mentions

- [Modifying RealityKit rendering using custom materials](./modifying-realitykit-rendering-using-custom-materials.md)

## Overview

`UnlitMaterial` materials do not respond to virtual or real lighting.

Add an `UnlitMaterial` to a model by setting it as one of the [`materials`](./modelcomponent/materials.md) in a [`ModelComponent`](./modelcomponent.md).

```swift
let unlitMaterial = UnlitMaterial(color: .red)
let model = ModelComponent(
    mesh: .generateBox(size: 1),
    materials: [unlitMaterial]
)
redBoxEntity.components.set(model)
```

For example, a [`SimpleMaterial`](./simplematerial.md) on the left, and an `UnlitMaterial` on the right:

| [`SimpleMaterial`](./simplematerial.md) | `UnlitMaterial` |
| --- | --- |
| ![A screenshot of a red cube in a living room scene. The cube is rounded on the edges, and appears to be made of a reflective plastic material.](https://developer.apple.com/tutorials/images/com.apple.RealityKit/simplematerial-not-metallic.jpg) | ![A screenshot of a red cube in a living room scene. The shape is of a cube observed from an angle above and to the right of it, and has no discernible edges as it has no response to lighting.](https://developer.apple.com/tutorials/images/com.apple.RealityKit/unlitmaterial-red.jpg) |

> **Note**: The blending mode of `UnlitMaterial` materials should be configured explicitly with the [`blending`](./unlitmaterial/blending-swift.property.md) property for transparent or translucent surfaces.  The `opaque` mode is used when unset.

## Topics

### Creating an unlit material
- [init()](./unlitmaterial/init%28%29.md)
  Creates an unlit material.
- [init(color: NSColor)](./unlitmaterial/init%28color%29-8xgq2.md)
  Creates an unlit material with the given base color.
- [init(applyPostProcessToneMap: Bool)](./unlitmaterial/init%28applypostprocesstonemap%29.md)
  Creates an UnlitMaterial with the given tone mapping setting
- [init(color: NSColor, applyPostProcessToneMap: Bool)](./unlitmaterial/init%28color,applypostprocesstonemap%29-899er.md)
  Creates an UnlitMaterial with the given color and tone mapping setting
- [init(program: UnlitMaterial.Program)](./unlitmaterial/init%28program%29.md)
- [init(texture: TextureResource)](./unlitmaterial/init%28texture%29.md)
  Creates a new unlit material with the provided color texture.
### Configuring base color
- [var color: UnlitMaterial.BaseColor](./unlitmaterial/color.md)
  The material’s base color.
- [var baseColor: MaterialColorParameter](./unlitmaterial/basecolor-swift.property.md)
  The base color of the material.
- [UnlitMaterial.BaseColor](./unlitmaterial/basecolor-swift.typealias.md)
  The type used to represent base color.
- [UnlitMaterial.Texture](./unlitmaterial/texture.md)
  The type used to represent textures.
### Tinting an unlit material
- [var tintColor: NSColor](./unlitmaterial/tintcolor-9v1sw.md)
  A tint color applied to the base color.
- [var tintColor: UIColor](./unlitmaterial/tintcolor-k1do.md)
  A tint color applied to the base color.
### Controlling opacity
- [var opacityThreshold: Float?](./unlitmaterial/opacitythreshold.md)
  A threshold below which RealityKit ignores opacity.
- [var blending: UnlitMaterial.Blending](./unlitmaterial/blending-swift.property.md)
  The transparency options for the material.
- [UnlitMaterial.Blending](./unlitmaterial/blending-swift.typealias.md)
  The type used to represent opacity information.
### Modifying texture coordinates
- [var textureCoordinateTransform: UnlitMaterial.TextureCoordinateTransform](./unlitmaterial/texturecoordinatetransform-swift.property.md)
  A two-dimensional transformation to apply to the entity’s primary texture coordinates.
- [var secondaryTextureCoordinateTransform: UnlitMaterial.TextureCoordinateTransform](./unlitmaterial/secondarytexturecoordinatetransform.md)
  A two-dimensional transformation to apply to the entity’s secondary texture coordinates.
- [UnlitMaterial.TextureCoordinateTransform](./unlitmaterial/texturecoordinatetransform-swift.typealias.md)
  An alias for the texture coordinate transform that’s appropriate for this material class.
### Culling unnecessary polygons
- [var faceCulling: UnlitMaterial.FaceCulling](./unlitmaterial/faceculling-swift.property.md)
- [UnlitMaterial.FaceCulling](./unlitmaterial/faceculling-swift.typealias.md)
  An alias for the cull mode object that’s appropriate for this material class.
### Setting depth testing properties
- [var readsDepth: Bool](./unlitmaterial/readsdepth.md)
  A boolean value that determines whether this material performs the depth test by reading RealityKit’s depth buffer.
- [var writesDepth: Bool](./unlitmaterial/writesdepth.md)
  A boolean value that determines whether this material writes its depth into RealityKit’s depth buffer.
### Setting shader properties
- [var program: UnlitMaterial.Program](./unlitmaterial/program-swift.property.md)
- [UnlitMaterial.Program](./unlitmaterial/program-swift.class.md)
  An object that represents the backing shader compilation required for unlit materials.
### Rasterizing triangles
- [var triangleFillMode: UnlitMaterial.TriangleFillMode](./unlitmaterial/trianglefillmode-swift.property.md)
  The object that controls how RealityKit draws triangles.
- [UnlitMaterial.TriangleFillMode](./unlitmaterial/trianglefillmode-swift.typealias.md)
### Initializers
- [init(color:)](./unlitmaterial/init%28color%29.md)
  Creates an unlit material with the given base color.
- [init(color:applyPostProcessToneMap:)](./unlitmaterial/init%28color,applypostprocesstonemap%29.md)
  Creates an UnlitMaterial with the given color and tone mapping setting

## Relationships

### Conforms To
- [Material](./material.md)

## See Also

### Unlit materials
- [UnlitMaterial.BaseColor](./unlitmaterial/basecolor-swift.typealias.md)
  The type used to represent base color.
- [UnlitMaterial.Blending](./unlitmaterial/blending-swift.typealias.md)
  The type used to represent opacity information.
- [UnlitMaterial.Texture](./unlitmaterial/texture.md)
  The type used to represent textures.
- [UnlitMaterial.FaceCulling](./unlitmaterial/faceculling-swift.typealias.md)
  An alias for the cull mode object that’s appropriate for this material class.
- [UnlitMaterial.TextureCoordinateTransform](./unlitmaterial/texturecoordinatetransform-swift.typealias.md)
  An alias for the texture coordinate transform that’s appropriate for this material class.
- [UnlitMaterial.TriangleFillMode](./unlitmaterial/trianglefillmode-swift.typealias.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/unlitmaterial)*