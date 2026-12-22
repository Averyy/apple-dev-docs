# LitLightingModel

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

Configuration for RealityKit’s physically based lighting model.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct LitLightingModel
```

## Topics

### Creating a lit lighting model
- [init()](./litlightingmodel/init%28%29.md)
### Configuring shading models
- [var diffuseModel: LitLightingModel.DiffuseModel](./litlightingmodel/diffusemodel-swift.property.md)
  The diffuse algorithm to use.
- [LitLightingModel.DiffuseModel](./litlightingmodel/diffusemodel-swift.enum.md)
  The diffuse lighting algorithm used in a [`LitLightingModel`](./litlightingmodel.md).
- [var specularModel: LitLightingModel.SpecularModel](./litlightingmodel/specularmodel-swift.property.md)
  The specular algorithm to use.
- [LitLightingModel.SpecularModel](./litlightingmodel/specularmodel-swift.enum.md)
  The specular lighting algorithm used in a [`LitLightingModel`](./litlightingmodel.md).
### Enabling lighting features
- [var isSubsurfaceScatteringEnabled: Bool](./litlightingmodel/issubsurfacescatteringenabled.md)
  Whether to include subsurface scattering in the lighting calculation.
- [var isClearcoatEnabled: Bool](./litlightingmodel/isclearcoatenabled.md)
  Whether to include a clearcoat layer in the lighting calculation.
- [var isMultiscatteringEnabled: Bool](./litlightingmodel/ismultiscatteringenabled.md)
  Whether to account for multiple scattering between microfacets.
- [var isBentNormalEnabled: Bool](./litlightingmodel/isbentnormalenabled.md)
  Whether to apply bent normal maps to improve ambient occlusion accuracy.

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Lighting models
- [enum LightingModel](./lightingmodel.md)
  The lighting model used by a [`ShaderGraphMaterial.Program`](./shadergraphmaterial/program-swift.struct.md).
- [struct UnlitLightingModel](./unlitlightingmodel.md)
  Configuration for an unlit lighting model, which renders without any light interaction.
- [struct HairLightingModel](./hairlightingmodel.md)
  Configuration for RealityKit’s hair lighting model.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/litlightingmodel)*