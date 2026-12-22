# setInstanceTransforms(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Assigns or clears the transform buffer for GPU instancing.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func setInstanceTransforms(_ instanceTransforms: LowLevelInstanceTransformResource?) throws(LowLevelRenderContextError)
```

## Discussion

> **Throws**: [`LowLevelRenderContextError`](../lowlevelrendercontexterror.md) if `instanceTransforms` is incompatible with this instance.

## Parameters

- `instanceTransforms`: The transform buffer to assign, or `nil` to revert to single-instance rendering.

## See Also

### Positioning instances
- [var instanceTransforms: LowLevelInstanceTransformResource?](./instancetransforms.md)
  The transform buffer for GPU instancing, or `nil` for single-instance rendering.
- [var transform: simd_float4x4](./transform.md)
  The local-to-world transform applied to this mesh instance.
- [var bounds: BoundingSphereBox?](./bounds.md)
  The bounds of this mesh instance, in model space, or `nil` to derive bounds from the mesh part.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmeshinstance/setinstancetransforms(_:))*