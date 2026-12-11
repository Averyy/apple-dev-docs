# scissorRects

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

Per-camera scissor rectangles within the render target.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var scissorRects: [MTLScissorRect]? { get set }
```

## Discussion

Corresponds to `MTLRenderCommandEncoder.setScissorRects(_:)`.

## See Also

### Setting the viewport
- [var viewports: [MTLViewport]?](./viewports.md)
  Per-camera viewport rectangles within the render target.
- [var rasterizationRateMap: (any MTLRasterizationRateMap)?](./rasterizationratemap.md)
  The rasterization rate map to use when rendering.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/output-swift.struct/scissorrects)*