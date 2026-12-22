# faceCulling

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

A process in which the system specifies polygons to remove before rendering a mesh using this material.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
var faceCulling: ShaderGraphMaterial.FaceCulling { get set }
```

## Discussion

To improve performance, RealityKit culls polygons, or faces, that it determines won’t be visible. Discarding faces that aren’t part of the final render eliminates the need to do any calculations for those faces.

RealityKit recognizes when a face aims toward the camera (a front face) or away from the camera (a back face). This value controls the type of faces RealityKit culls.

This value defaults to [`MaterialParameterTypes.FaceCulling.back`](../materialparametertypes/faceculling/back.md), which means RealityKit removes faces that point away from the camera. Most of the time, this is the correct behavior, because back faces are usually obscured by other front-facing polygons.

You can change the culling behavior to cull front faces instead or to turn off face culling altogether, but be aware that turning off face culling results in less efficient rendering and may negatively impact your app’s frame rate.

## See Also

### Configuring rendering
- [var triangleFillMode: ShaderGraphMaterial.TriangleFillMode](./trianglefillmode-swift.property.md)
  The object that controls how RealityKit draws triangles.
- [var readsDepth: Bool](./readsdepth.md)
  A boolean value that determines whether this material performs the depth test by reading RealityKit’s depth buffer.
- [var writesDepth: Bool](./writesdepth.md)
  A boolean value that determines whether this material writes its depth into RealityKit’s depth buffer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shadergraphmaterial/faceculling-swift.property)*