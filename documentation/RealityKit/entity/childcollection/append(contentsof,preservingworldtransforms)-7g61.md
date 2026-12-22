# append(contentsOf:preservingWorldTransforms:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Adds the specified list of entity as children to this entity.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 26.0+
- visionOS

## Declaration

```swift
@MainActor
@preconcurrency func append<S>(contentsOf sequence: S, preservingWorldTransforms: Bool = false) where S : Sequence, S.Element : Entity
```

**Other overloads**:

```swift
@MainActor
@preconcurrency func append(contentsOf array: [Entity], preservingWorldTransforms: Bool = false)
```

```swift
@MainActor
@preconcurrency func append(contentsOf children: Entity.ChildCollection, preservingWorldTransforms: Bool = false)
```

## Parameters

- `sequence`: The child entities to add to the collection.
- `preservingWorldTransforms`: `true` to preserve the world transform. `false` to preserve the relative transform. (Use `true` if the entities should keep its effective location and size in the scene!)

## See Also

### Adding entities
- [func append(contentsOf: Entity.ChildCollection, preservingWorldTransforms: Bool)](./append%28contentsof,preservingworldtransforms%29-4cjpz.md)
  Moves all `children` to be children of this entity.
- [func append(Entity, preservingWorldTransform: Bool)](./append%28_,preservingworldtransform%29.md)
  Adds the specified entity as a child to this entity.
- [func append<S>(contentsOf: S)](./append%28contentsof%29.md)
  Adds the specified list of entity as children to this entity.
- [func append(contentsOf: [Entity], preservingWorldTransforms: Bool)](./append%28contentsof,preservingworldtransforms%29-7p4hd.md)
  Adds the specified list of entity as children to this entity.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/entity/childcollection/append(contentsof:preservingworldtransforms:)-7g61)*