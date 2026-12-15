# remove(at:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Removes the specified child from this entity.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 1.0+

## Declaration

```swift
@MainActor
@preconcurrency func remove(at index: Int)
```

## Parameters

- `index`: The index of the child entity to remove from the collection.

## See Also

### Removing entities
- [func remove(Entity, preservingWorldTransform: Bool)](./remove%28_,preservingworldtransform%29.md)
  Removes the specified child from this entity.
- [func remove(at: Int, preservingWorldTransform: Bool)](./remove%28at,preservingworldtransform%29.md)
  Removes the specified child from this entity.
- [func removeAll(preservingWorldTransforms: Bool)](./removeall%28preservingworldtransforms%29.md)
- [func removeAll(keepCapacity: Bool, preservingWorldTransforms: Bool)](./removeall%28keepcapacity,preservingworldtransforms%29.md)
  Removes all children from this entity.
- [func remove(Entity)](./remove%28_%29.md)
  Removes the specified child from this entity.
- [func removeAll()](./removeall%28%29.md)
  Removes all children from this entity.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/entity/childcollection/remove(at:))*