# rasterizationRateMap

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The rasterization rate map to use when rendering.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var rasterizationRateMap: (any MTLRasterizationRateMap)? { get set }
```

## Discussion

Corresponds to `MTLRenderPassDescriptor.rasterizationRateMap`.

## See Also

### Setting the viewport
- [var viewports: [MTLViewport]?](./viewports.md)
  Per-camera viewport rectangles within the render target.
- [var scissorRects: [MTLScissorRect]?](./scissorrects.md)
  Per-camera scissor rectangles within the render target.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/output-swift.struct/rasterizationratemap)*