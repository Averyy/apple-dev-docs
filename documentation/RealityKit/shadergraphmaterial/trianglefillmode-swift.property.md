# triangleFillMode

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The object that controls how RealityKit draws triangles.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 1.0+

## Declaration

```swift
var triangleFillMode: ShaderGraphMaterial.TriangleFillMode { get set }
```

## Discussion

A value of [`MaterialParameterTypes.TriangleFillMode.fill`](../materialparametertypes/trianglefillmode/fill.md) causes RealityKit to draw triangles normally, while a value of  [`MaterialParameterTypes.TriangleFillMode.lines`](../materialparametertypes/trianglefillmode/lines.md) turns on wireframe rendering.

## See Also

### Configuring rendering
- [var faceCulling: ShaderGraphMaterial.FaceCulling](./faceculling-swift.property.md)
  A process in which the system specifies polygons to remove before rendering a mesh using this material.
- [var readsDepth: Bool](./readsdepth.md)
  A boolean value that determines whether this material performs the depth test by reading RealityKit’s depth buffer.
- [var writesDepth: Bool](./writesdepth.md)
  A boolean value that determines whether this material writes its depth into RealityKit’s depth buffer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shadergraphmaterial/trianglefillmode-swift.property)*