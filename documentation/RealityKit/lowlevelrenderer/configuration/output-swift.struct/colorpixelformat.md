# colorPixelFormat

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The pixel format of the color attachment, or `nil` for depth-only passes.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var colorPixelFormat: MTLPixelFormat? { get set }
```

## Discussion

Corresponds to `MTLRenderPassColorAttachmentDescriptor.texture.pixelFormat`.

## See Also

### Specifying pixel formats
- [var depthPixelFormat: MTLPixelFormat?](./depthpixelformat.md)
  The pixel format of the depth attachment, or `nil` to omit depth.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/configuration/output-swift.struct/colorpixelformat)*