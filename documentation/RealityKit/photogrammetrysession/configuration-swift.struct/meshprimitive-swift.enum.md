# PhotogrammetrySession.Configuration.MeshPrimitive

**Framework**: RealityKit  
**Kind**: enum  
**Role**: Enumeration

The type of geometric mesh primitives to create in model output

**Availability**:
- Mac Catalyst 18.0+
- macOS 15.0+

## Declaration

```swift
enum MeshPrimitive
```

## Topics

### Enumeration Cases
- [PhotogrammetrySession.Configuration.MeshPrimitive.quad](./meshprimitive-swift.enum/quad.md)
- [PhotogrammetrySession.Configuration.MeshPrimitive.triangle](./meshprimitive-swift.enum/triangle.md)

## Relationships

### Conforms To
- [Equatable](../../../Swift/equatable.md)
- [Hashable](../../../Swift/hashable.md)
- [Sendable](../../../Swift/sendable.md)
- [SendableMetatype](../../../Swift/sendablemetatype.md)

## See Also

### Configuring the mesh output
- [var meshPrimitive: PhotogrammetrySession.Configuration.MeshPrimitive](./meshprimitive-swift.property.md)
  On macOS, this property can be used to change the output geometry mesh primitive for all output geometry in the session, regardless of `Detail` setting. This will also change the mesh primitives in both OBJ and USD outputs. By default, triangle meshes are created.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysession/configuration-swift.struct/meshprimitive-swift.enum)*