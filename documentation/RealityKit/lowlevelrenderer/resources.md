# LowLevelRenderer.Resources

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

Prepared GPU resources for a renderer.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct Resources
```

## Topics

### Creating resources
- [init(configuration: LowLevelRenderer.Configuration, renderContext: any LowLevelRenderContext) async throws](./resources/init%28configuration,rendercontext%29.md)
  Asynchronously compiles all shader and pipeline resources for the given configuration and render context.

## See Also

### Rendering a frame
- [func render(using: any MTLCommandBuffer, (inout LowLevelRenderer.RenderState) -> ())](./render%28using,_%29.md)
  Encodes draw calls for the frame into the given command buffer using a caller-controlled render callback.
- [LowLevelRenderer.RenderState](./renderstate.md)
  The per-frame render state passed to the `render(using:_:)` callback.
- [var time: Float](./time.md)
  The scene time, in seconds, that the renderer passes to shaders as a uniform.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/resources)*