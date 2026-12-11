# count

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The number of instance slots in this array.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final var count: Int { get }
```

## Discussion

Represents the total capacity allocated at creation time; some slots may be unoccupied. Use `setMeshInstance(_:index:)` to populate slots and the `subscript` to check occupancy.

## See Also

### Setting mesh instances
- [func setMeshInstance(LowLevelMeshInstanceArray.Element, index: Int) throws(LowLevelRenderContextError)](./setmeshinstance%28_,index%29.md)
  Assigns a mesh instance to the slot at the given index, or clears the slot if the instance is nil.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmeshinstancearray/count)*