# LowLevelMesh.Descriptor

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

An object that describes the data format and layout of the buffers in a low-level mesh.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
struct Descriptor
```

## Topics

### Creating a low-level mesh descriptor
- [init(vertexCapacity: Int, vertexAttributes: [LowLevelMesh.Attribute], vertexLayouts: [LowLevelMesh.Layout], indexCapacity: Int, indexType: MTLIndexType)](./descriptor-swift.struct/init%28vertexcapacity,vertexattributes,vertexlayouts,indexcapacity,indextype%29.md)
  Creates a descriptor for a low-level mesh.
### Defining the descriptor’s contents
- [var indexType: MTLIndexType](./descriptor-swift.struct/indextype.md)
  The data type of the indices that the index buffer stores.
- [var vertexAttributes: [LowLevelMesh.Attribute]](./descriptor-swift.struct/vertexattributes.md)
  An array that describes the vertex input attributes to a vertex function.
- [var vertexLayouts: [LowLevelMesh.Layout]](./descriptor-swift.struct/vertexlayouts.md)
  The list of layouts.
- [var vertexBufferCount: Int](./descriptor-swift.struct/vertexbuffercount.md)
  The number of buffers this descriptor uses.
### Defining the descriptor’s limits
- [var vertexCapacity: Int](./descriptor-swift.struct/vertexcapacity.md)
  The number of vertices to allocate space for.
- [var indexCapacity: Int](./descriptor-swift.struct/indexcapacity.md)
  The number of indices to allocate space for.
- [static let maxVertexBufferCount: Int](./descriptor-swift.struct/maxvertexbuffercount.md)
  The maximum number of separate buffers the system supports.
### Creating a descriptor
- [init(vertexCapacity: Int, vertexAttributes: [LowLevelMesh.Attribute], vertexLayouts: [LowLevelMesh.Layout], indexCapacity: Int, indexType: MTLIndexType, instanceCapacity: Int)](./descriptor-swift.struct/init%28vertexcapacity,vertexattributes,vertexlayouts,indexcapacity,indextype,instancecapacity%29.md)
  Creates a descriptor for a low-level mesh.
### Configuring instancing
- [var instanceCapacity: Int](./descriptor-swift.struct/instancecapacity.md)
  The maximum number of instances the mesh supports.
### Configuring primitive restart
- [var allowsPrimitiveRestart: Bool](./descriptor-swift.struct/allowsprimitiverestart.md)
  When true, primitive-restart index values (0xFFFF for .uint16, 0xFFFFFFFF for .uint32) are permitted in the index buffer. Every part must then use a strip topology (.triangleStrip or .lineStrip); any other topology is rejected.

## Relationships

### Conforms To
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Updatable meshes
- [Integrating virtual objects with your environment](../integrating-virtual-objects-with-your-environment.md)
  Create an immersive game using native anchor support, environmental blending, model manipulation, and mesh instance duplication.
- [Creating a spatial drawing app with RealityKit](../creating-a-spatial-drawing-app-with-realitykit.md)
  Use low-level mesh and texture APIs to achieve fast updates to a person’s brush strokes by integrating RealityKit with ARKit and SwiftUI.
- [Creating a plane with low-level mesh](../creating-a-plane-with-low-level-mesh.md)
  Create a low-level mesh and set its vertex positions and normals to form a plane.
- [class LowLevelMesh](../lowlevelmesh.md)
  A container for vertex data that you can use to create and update meshes using your own format.
- [LowLevelMesh.Part](./part.md)
  An object that describes a range of primitives to display, and their material index.
- [LowLevelMesh.Layout](./layout.md)
  An object that describes a set of attributes that share a buffer index, offset, and stride.
- [LowLevelMesh.Attribute](./attribute.md)
  An object that determines how to store vertex attribute data in memory and map it to RealityKit shader attributes.
- [LowLevelMesh.VertexSemantic](./vertexsemantic.md)
  Designates the intended usage of a vertex attribute.
- [LowLevelMesh.PartsCollection](./partscollection.md)
  An object that holds a mutable collection low-level mesh parts.
- [class LowLevelBuffer](../lowlevelbuffer.md)
  A container for buffer data that you can read and update from the CPU or the GPU.
- [class LowLevelInstanceData](../lowlevelinstancedata.md)
  A container for the transforms of mesh instances that you can update from the CPU or the GPU.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmesh/descriptor-swift.struct)*