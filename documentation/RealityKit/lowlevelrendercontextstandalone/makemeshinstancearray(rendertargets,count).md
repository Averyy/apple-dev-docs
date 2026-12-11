# makeMeshInstanceArray(renderTargets:count:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Creates a fixed-capacity ordered collection of mesh instances for the given render targets.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func makeMeshInstanceArray(renderTargets: LowLevelRenderTarget.DescriptorSet, count: Int) throws -> LowLevelMeshInstanceArray
```

## Return Value

A newly created [`LowLevelMeshInstanceArray`](../lowlevelmeshinstancearray.md).

## Discussion

Pass the resulting array to [`setMeshInstances(_:at:)`](../lowlevelrenderer/setmeshinstances%28_,at%29.md) to submit it for rendering.

> **Throws**: An error if allocation fails.

## Parameters

- `renderTargets`: The set of render target descriptors this array must be compatible with.
- `count`: The maximum number of mesh instance slots to allocate.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrendercontextstandalone/makemeshinstancearray(rendertargets:count:))*