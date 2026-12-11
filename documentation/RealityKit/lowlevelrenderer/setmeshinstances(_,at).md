# setMeshInstances(_:at:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Assigns a mesh instance array to the given slot index.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func setMeshInstances(_ meshInstances: LowLevelMeshInstanceArray?, at index: Int) throws(LowLevelRendererError)
```

## Discussion

> **Throws**: [`LowLevelRendererError`](../lowlevelrenderererror.md) if the renderer’s render target descriptor is not contained in the array’s descriptor set.

## Parameters

- `meshInstances`: The mesh instance array to assign, or `nil` to clear the slot.
- `index`: The zero-based slot index to assign to. Must be within `0..<meshInstancesArrayCount`.

## See Also

### Managing mesh instances
- [func meshInstances(at: Int) -> LowLevelMeshInstanceArray?](./meshinstances%28at%29.md)
  Returns the mesh instance array at the given slot index, or `nil` if the slot is unoccupied.
- [var meshInstancesArrayCount: Int](./meshinstancesarraycount.md)
  The number of mesh instance array slots.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/setmeshinstances(_:at:))*