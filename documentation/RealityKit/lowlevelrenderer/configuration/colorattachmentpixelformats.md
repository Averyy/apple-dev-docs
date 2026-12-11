# colorAttachmentPixelFormats

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The pixel formats of the color attachments in the render pass the renderer encodes into.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var colorAttachmentPixelFormats: [MTLPixelFormat] { get }
```

## Discussion

Use these formats when compiling your own `MTLRenderPipelineState` objects for draw calls issued inside the `render(using:_:)` callback.

## See Also

### Configuring pixel formats
- [var depthAttachmentPixelFormat: MTLPixelFormat](./depthattachmentpixelformat.md)
  The pixel format of the depth attachment in the render pass the renderer encodes into.
- [var stencilAttachmentPixelFormat: MTLPixelFormat](./stencilattachmentpixelformat.md)
  The pixel format of the stencil attachment in the render pass the renderer encodes into.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/configuration/colorattachmentpixelformats)*