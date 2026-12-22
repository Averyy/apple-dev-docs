# lightingModel

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The lighting model that the material uses.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 26.0+

## Declaration

```swift
var lightingModel: CustomMaterial.LightingModel { get }
```

## Mentions

- [Modifying RealityKit rendering using custom materials](../modifying-realitykit-rendering-using-custom-materials.md)

## Discussion

A custom material’s lighting model determines exactly how RealityKit uses the values set in your surface shader’s to render the entity.

Custom materials supports the following lighting models:

| Lighting Model | Description | Supported Shader Outputs |
| --- | --- | --- |
| `.lit` | Uses physically based rendering techniques, but excludes clearcoat. | All except `set_clearcoat()` and `set_clearcoat_roughness()` |
| `.clearcoat` | Uses physically based rendering techniques, including clearcoat. | All |
| `.unlit` | Renders without any shading or lighting calculations. The result is similar to using an [`UnlitMaterial`](../unlitmaterial.md). | Uses `set_emissive_color()` only |

## See Also

### Setting shader properties
- [var program: CustomMaterial.Program](./program-swift.property.md)
- [var custom: CustomMaterial.Custom](./custom-swift.property.md)
  User-defined properties for the material’s shader functions.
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
- [static var supportsMutableUniformsResources: Bool](./supportsmutableuniformsresources.md)
  Whether the current device supports resource storage within the WithMutableUniforms API.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/custommaterial/lightingmodel-swift.property)*