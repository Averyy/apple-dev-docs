# LowLevelDeformation.Pipeline.Descriptor.BlendShape.VertexSemanticOutputs

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

Identifies which tangent-frame attributes are blended in addition to positions.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct VertexSemanticOutputs
```

## Topics

### Type Properties
- [static let normal: LowLevelDeformation.Pipeline.Descriptor.BlendShape.VertexSemanticOutputs](./vertexsemanticoutputs/normal.md)
- [static let tangent: LowLevelDeformation.Pipeline.Descriptor.BlendShape.VertexSemanticOutputs](./vertexsemanticoutputs/tangent.md)

## Relationships

### Conforms To
- [Equatable](../../../../../Swift/equatable.md)
- [ExpressibleByArrayLiteral](../../../../../Swift/expressiblebyarrayliteral.md)
- [OptionSet](../../../../../Swift/optionset.md)
- [RawRepresentable](../../../../../Swift/rawrepresentable.md)
- [Sendable](../../../../../Swift/sendable.md)
- [SendableMetatype](../../../../../Swift/sendablemetatype.md)
- [SetAlgebra](../../../../../Swift/setalgebra.md)

## See Also

### Configuring blended attributes
- [var blendsOutputs: LowLevelDeformation.Pipeline.Descriptor.BlendShape.VertexSemanticOutputs](./blendsoutputs.md)
  Indicates which vertices of the tangent frame are blended in addition to positions. Currently supported: [normal|tangent]
- [var computesBitangent: Bool](./computesbitangent.md)
  Indicates if bitangents should be recomputed from blended normals and tangents. Only valid if blendsOutputs = [normal, tangent].


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowleveldeformation/pipeline/descriptor/blendshape-swift.struct/vertexsemanticoutputs)*