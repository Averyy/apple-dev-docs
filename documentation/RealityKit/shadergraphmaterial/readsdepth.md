# readsDepth

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

A boolean value that determines whether this material performs the depth test by reading RealityKit’s depth buffer.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
var readsDepth: Bool { get set }
```

## Discussion

If true, meshes with this material will depth test each of their fragments when being rendered. If an object that writes depth is in front of this material, this material will be hidden.

If false, meshes with this material will ignore the depth test, and always render all of their fragments during their draw call, regardless of the positioning of other objects in the scene. Note that other objects may still render on top of this material, depending on draw order.

The default value is true.

## See Also

### Configuring rendering
- [var faceCulling: ShaderGraphMaterial.FaceCulling](./faceculling-swift.property.md)
  A process in which the system specifies polygons to remove before rendering a mesh using this material.
- [var triangleFillMode: ShaderGraphMaterial.TriangleFillMode](./trianglefillmode-swift.property.md)
  The object that controls how RealityKit draws triangles.
- [var writesDepth: Bool](./writesdepth.md)
  A boolean value that determines whether this material writes its depth into RealityKit’s depth buffer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shadergraphmaterial/readsdepth)*