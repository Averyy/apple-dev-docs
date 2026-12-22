# LowLevelRenderer.Configuration

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

The configuration for a renderer.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct Configuration
```

## Topics

### Creating a configuration
- [init(output: LowLevelRenderer.Configuration.Output, rasterSampleCount: Int, enableTonemap: Bool, enableColorMatch: Bool, alphaPremultiply: Bool, maxCameraCount: Int)](./configuration/init%28output,rastersamplecount,enabletonemap,enablecolormatch,alphapremultiply,maxcameracount%29.md)
  Creates a configuration with the given output format, MSAA sample count, and flags.
### Specifying the output
- [var output: LowLevelRenderer.Configuration.Output](./configuration/output-swift.property.md)
  The pixel format configuration for this renderer’s output attachments.
- [LowLevelRenderer.Configuration.Output](./configuration/output-swift.struct.md)
  The pixel format configuration for a renderer’s output attachments.
- [var renderTargetDescriptor: LowLevelRenderTarget.Descriptor](./configuration/rendertargetdescriptor.md)
  The render target descriptor derived from this configuration’s [`output`](./configuration/output-swift.property.md).
### Configuring pixel formats
- [var colorAttachmentPixelFormats: [MTLPixelFormat]](./configuration/colorattachmentpixelformats.md)
  The pixel formats of the color attachments in the render pass the renderer encodes into.
- [var depthAttachmentPixelFormat: MTLPixelFormat](./configuration/depthattachmentpixelformat.md)
  The pixel format of the depth attachment in the render pass the renderer encodes into.
- [var stencilAttachmentPixelFormat: MTLPixelFormat](./configuration/stencilattachmentpixelformat.md)
  The pixel format of the stencil attachment in the render pass the renderer encodes into.
### Tuning rendering options
- [var rasterSampleCount: Int](./configuration/rastersamplecount.md)
  The number of samples per pixel for MSAA.
- [var enableTonemap: Bool](./configuration/enabletonemap.md)
  A Boolean value that indicates whether output values are tone-mapped to the target pixel format’s range before being written to the output texture.
- [var enableColorMatch: Bool](./configuration/enablecolormatch.md)
  A Boolean value that indicates whether the renderer applies a gamut conversion matrix during resolve, converting from the renderer’s working color space to the output display’s color space.
- [var alphaPremultiply: Bool](./configuration/alphapremultiply.md)
  A Boolean value that indicates whether the renderer divides content by alpha before applying tonemap and color match, then multiplies by alpha before final texture output.
- [var maxCameraCount: Int](./configuration/maxcameracount.md)
  The maximum number of simultaneous cameras supported.

## Relationships

### Conforms To
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Creating a renderer
- [convenience init(configuration: LowLevelRenderer.Configuration, renderContext: any LowLevelRenderContext) async throws](./init%28configuration,rendercontext%29.md)
  Creates a renderer, asynchronously compiling all required GPU resources.
- [init(resources: LowLevelRenderer.Resources) throws(LowLevelRendererError)](./init%28resources%29.md)
  Creates a renderer using pre-compiled GPU resources.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/configuration)*