# render(using:_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Encodes draw calls for the frame into the given command buffer using a caller-controlled render callback.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func render(using commandBuffer: any MTLCommandBuffer, _ callback: @_lifetime(0: copy 0) (inout LowLevelRenderer.RenderState) -> ())
```

## Discussion

Inside the callback, call `state.render(meshInstancesArrayIndex:meshInstanceIndex:)` or `state.render(meshInstancesArrayIndex:range:)` to encode draw calls in any order. You control which instances are drawn and in what sequence — use `sortMeshInstances(_:indices:configuration:)` for built-in depth sorting, `cullMeshInstances(_:indices:configuration:)` to remove instances outside the view frustum before drawing, or supply your own ordering.

You are responsible for committing the command buffer after this call returns.

## Parameters

- `commandBuffer`: The Metal command buffer to encode draw calls into.
- `callback`: A closure that receives a `RenderState` and issues draw calls.

## See Also

### Rendering a frame
- [LowLevelRenderer.RenderState](./renderstate.md)
  The per-frame render state passed to the `render(using:_:)` callback.
- [LowLevelRenderer.Resources](./resources.md)
  Prepared GPU resources for a renderer.
- [var time: Float](./time.md)
  The scene time, in seconds, that the renderer passes to shaders as a uniform.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/render(using:_:))*