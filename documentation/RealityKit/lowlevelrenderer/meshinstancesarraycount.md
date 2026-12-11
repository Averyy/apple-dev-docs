# meshInstancesArrayCount

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The number of mesh instance array slots.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final var meshInstancesArrayCount: Int { get set }
```

## Discussion

Increase this value before calling `setMeshInstances(_:at:)` to assign arrays to slots. Setting this to a smaller value removes trailing slots.

## See Also

### Managing mesh instances
- [func meshInstances(at: Int) -> LowLevelMeshInstanceArray?](./meshinstances%28at%29.md)
  Returns the mesh instance array at the given slot index, or `nil` if the slot is unoccupied.
- [func setMeshInstances(LowLevelMeshInstanceArray?, at: Int) throws(LowLevelRendererError)](./setmeshinstances%28_,at%29.md)
  Assigns a mesh instance array to the given slot index.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/meshinstancesarraycount)*