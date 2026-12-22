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
var triangleFillMode: PortalMaterial.TriangleFillMode { get set }
```

## Discussion

A value of [`MaterialParameterTypes.TriangleFillMode.fill`](../materialparametertypes/trianglefillmode/fill.md) causes RealityKit to draw triangles normally, while a value of  [`MaterialParameterTypes.TriangleFillMode.lines`](../materialparametertypes/trianglefillmode/lines.md) turns on wireframe rendering.

## See Also

### Rasterizing triangles
- [PortalMaterial.TriangleFillMode](./trianglefillmode-swift.typealias.md)
  An alias for the triangle fill mode object that’s appropriate for this material class.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/portalmaterial/trianglefillmode-swift.property)*