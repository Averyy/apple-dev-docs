# geometryBindTransform

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The geometry bind transform applied to vertex positions before the joint skinning math.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var geometryBindTransform: simd_float4x4 { get nonmutating set }
```

## Discussion

Defaults to `matrix_identity_float4x4`. Can be changed between `encode()` calls.

## See Also

### Configuring skinning data
- [func setJointTransforms(any MTLBuffer, offset: Int) throws](./setjointtransforms%28_,offset%29.md)
  Sets the buffer containing joint transform matrices.
- [func setInfluenceWeights(any MTLBuffer, offset: Int) throws](./setinfluenceweights%28_,offset%29.md)
  Sets the buffer containing per-vertex influence weights.
- [func setInverseBindPoses(any MTLBuffer, offset: Int) throws](./setinversebindposes%28_,offset%29.md)
  Sets the buffer containing inverse bind-pose matrices.
- [func replaceInfluenceJointIndices<R>((inout MutableRawSpan) -> R) throws -> R](./replaceinfluencejointindices%28_%29.md)
  Fills the influence joint index buffer using the given closure.    /// After the closure returns, the framework validates every index. An out-of-range index causes a throw.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowleveldeformation/skinning-swift.struct/geometrybindtransform)*