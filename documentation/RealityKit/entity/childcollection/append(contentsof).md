# append(contentsOf:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Adds the specified list of entity as children to this entity.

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
@preconcurrency func append<S>(contentsOf sequence: S) where S : Sequence, S.Element : Entity
```

## Parameters

- `sequence`: The child entities to add to the collection.

## See Also

### Adding entities
- [func append<S>(contentsOf: S, preservingWorldTransforms: Bool)](./append%28contentsof,preservingworldtransforms%29-7g61.md)
  Adds the specified list of entity as children to this entity.
- [func append(contentsOf: Entity.ChildCollection, preservingWorldTransforms: Bool)](./append%28contentsof,preservingworldtransforms%29-4cjpz.md)
  Moves all `children` to be children of this entity.
- [func append(Entity, preservingWorldTransform: Bool)](./append%28_,preservingworldtransform%29.md)
  Adds the specified entity as a child to this entity.
- [func append(contentsOf: [Entity], preservingWorldTransforms: Bool)](./append%28contentsof,preservingworldtransforms%29-7p4hd.md)
  Adds the specified list of entity as children to this entity.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/entity/childcollection/append(contentsof:))*