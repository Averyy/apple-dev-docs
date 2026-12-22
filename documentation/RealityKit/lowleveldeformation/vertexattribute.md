# LowLevelDeformation.VertexAttribute

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

An object that describes the format and stride of a single vertex attribute.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct VertexAttribute
```

## Topics

### Creating a vertex attribute
- [init(semantic: LowLevelDeformation.VertexSemantic, format: MTLVertexFormat, stride: Int)](./vertexattribute/init%28semantic,format,stride%29.md)
  Creates a vertex attribute.
### Describing the attribute
- [var semantic: LowLevelDeformation.VertexSemantic](./vertexattribute/semantic.md)
  The semantic of the vertex attribute.
- [var format: MTLVertexFormat](./vertexattribute/format.md)
  The format of the vertex attribute.
### Accessing layout information
- [var stride: Int](./vertexattribute/stride.md)
  The distance, in bytes, between consecutive vertices for this attribute.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Accessing mesh data
- [var input: LowLevelDeformation.Mesh](./input.md)
  The input vertex data for this deformation.
- [var output: LowLevelDeformation.Mesh](./output.md)
  The output vertex data for this deformation.
- [LowLevelDeformation.Mesh](./mesh.md)
  A handle to the input or output vertex data of a [`LowLevelDeformation`](../lowleveldeformation.md).
- [var vertexCount: Int](./vertexcount.md)
  The number of vertices in the mesh.
- [LowLevelDeformation.VertexSemantic](./vertexsemantic.md)
  Designates the intended usage of a vertex attribute.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowleveldeformation/vertexattribute)*