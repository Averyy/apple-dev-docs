# time

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The scene time, in seconds, that the renderer passes to shaders as a uniform.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final var time: Float { get set }
```

## See Also

### Rendering a frame
- [func render(using: any MTLCommandBuffer, (inout LowLevelRenderer.RenderState) -> ())](./render%28using,_%29.md)
  Encodes draw calls for the frame into the given command buffer using a caller-controlled render callback.
- [LowLevelRenderer.RenderState](./renderstate.md)
  The per-frame render state passed to the `render(using:_:)` callback.
- [LowLevelRenderer.Resources](./resources.md)
  Prepared GPU resources for a renderer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/time)*