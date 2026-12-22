# MeshDeformerComponent

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

The component that applies mesh deformations to an `Entity`.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct MeshDeformerComponent
```

## Topics

### Creating a deformer component
- [init(from: [MeshDeformationStack]) throws](./meshdeformercomponent/init%28from%29.md)
  Validates the deformation and throws errors if a configuration problem is detected.
### Configuring deformations
- [var deformations: [MeshDeformationStack]](./meshdeformercomponent/deformations.md)
  the deformations applied the entity

## Relationships

### Conforms To
- [Component](./component.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Deformers
- [protocol MeshDeformer](./meshdeformer.md)
  An interface for all deformation types in a deformation definition, both built-in and custom. The users overrides all functions to implement a custom `MeshDeformer`, and can in general ignore all but the constructors for built-in deformers.
- [struct SkinningDeformer](./skinningdeformer.md)
  A deformation that binds a 3D mesh to an underlying skeleton.
- [struct BlendShapeDeformer](./blendshapedeformer.md)
  A blend-shape deformation that interpolates between N meshes according to a weighted sum. Consumes information from the `BlendShapeWeightsComponent`
- [struct SubdivisionSurfaceDeformer](./subdivisionsurfacedeformer.md)
  OpenSubdiv surface deformation
- [struct RenormalizingDeformer](./renormalizingdeformer.md)
  Recalculates tangent frame based on current state of positions
- [struct BoundingBoxCalculator](./boundingboxcalculator.md)
  Calculates a bounding box based on the current state of the deformed positions.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/meshdeformercomponent)*