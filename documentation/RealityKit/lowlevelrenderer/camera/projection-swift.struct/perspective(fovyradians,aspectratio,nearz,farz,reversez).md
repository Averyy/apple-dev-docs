# perspective(fovYRadians:aspectRatio:nearZ:farZ:reverseZ:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Type Method

Creates a symmetric perspective projection from a vertical field-of-view angle.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
static func perspective(fovYRadians: Float, aspectRatio: Float, nearZ: Float, farZ: Float, reverseZ: Bool = true) -> LowLevelRenderer.Camera.Projection
```

## Return Value

A symmetric perspective [`LowLevelRenderer.Camera.Projection`](../projection-swift.struct.md).

## Parameters

- `fovYRadians`: The vertical field-of-view angle, in radians.
- `aspectRatio`: The ratio of the viewport width to its height.
- `nearZ`: The distance to the near clipping plane.
- `farZ`: The distance to the far clipping plane.
- `reverseZ`: If `true`, the depth range is reversed (1 at near, 0 at far). Defaults to `true`.

## See Also

### Creating perspective projections
- [static func perspective(leftTangent: Float, rightTangent: Float, topTangent: Float, bottomTangent: Float, nearZ: Float, farZ: Float, reverseZ: Bool) -> LowLevelRenderer.Camera.Projection](./perspective%28lefttangent,righttangent,toptangent,bottomtangent,nearz,farz,reversez%29.md)
  Creates an off-axis perspective projection from explicit frustum tangents.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/camera/projection-swift.struct/perspective(fovyradians:aspectratio:nearz:farz:reversez:))*