# meshPrimitive

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

On macOS, this property can be used to change the output geometry mesh primitive for all output geometry in the session, regardless of `Detail` setting. This will also change the mesh primitives in both OBJ and USD outputs. By default, triangle meshes are created.

**Availability**:
- Mac Catalyst 18.0+
- macOS 15.0+

## Declaration

```swift
var meshPrimitive: PhotogrammetrySession.Configuration.MeshPrimitive
```

## See Also

### Configuring the mesh output
- [PhotogrammetrySession.Configuration.MeshPrimitive](./meshprimitive-swift.enum.md)
  The type of geometric mesh primitives to create in model output


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysession/configuration-swift.struct/meshprimitive-swift.property)*