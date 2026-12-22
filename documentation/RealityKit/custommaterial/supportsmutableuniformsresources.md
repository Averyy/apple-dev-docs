# supportsMutableUniformsResources

**Framework**: RealityKit  
**Kind**: property  
**Role**: Type Property

Whether the current device supports resource storage within the WithMutableUniforms API.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 26.0+

## Declaration

```swift
static var supportsMutableUniformsResources: Bool
```

## Discussion

Ensure this is true before setting resources such as textures and buffers on `CustomMaterial.ResourceStorage`

## See Also

### Setting shader properties
- [var program: CustomMaterial.Program](./program-swift.property.md)
- [var custom: CustomMaterial.Custom](./custom-swift.property.md)
  User-defined properties for the material’s shader functions.
- [var lightingModel: CustomMaterial.LightingModel](./lightingmodel-swift.property.md)
  The lighting model that the material uses.
- [func withMutableUniforms<UniformsType>(ofType: UniformsType.Type, (inout UniformsType, inout CustomMaterial.ResourceStorage<UniformsType>) -> Void)](./withmutableuniforms%28oftype,_%29.md)
  Calls the given closure with an inout reference to the underlying storage bound to the custom uniforms argument of a surface shader and geometry modifier.
- [func withMutableUniforms<UniformsType>(ofType: UniformsType.Type, stage: CustomShaderStage, (inout UniformsType, inout CustomMaterial.ResourceStorage<UniformsType>) -> Void)](./withmutableuniforms%28oftype,stage,_%29.md)
  Calls the given closure with an inout reference to the underlying storage bound to the custom uniforms argument of a surface shader or geometry modifier.
- [CustomMaterial.Program](./program-swift.class.md)
  An object that represents the backing shader compilation required for custom materials.
- [CustomMaterial.GeometryModifier](./geometrymodifier.md)
  The custom material’s optional shader function that can manipulate an entity’s vertex data.
- [CustomMaterial.SurfaceShader](./surfaceshader.md)
  The custom material’s surface shader function.
- [CustomMaterial.LightingModel](./lightingmodel-swift.enum.md)
  An object that defines how the framework renders a custom material.
- [CustomMaterial.ResourceStorage](./resourcestorage.md)
  A container for resources that will be encoded into a CustomMaterial’s custom uniforms argument buffer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/custommaterial/supportsmutableuniformsresources)*