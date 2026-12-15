# replaceAll(_:preservingWorldTransforms:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Removes all children from this entity and adds the specified list of entities as the new children.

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
@preconcurrency func replaceAll<S>(_ children: S, preservingWorldTransforms: Bool = false) where S : Sequence, S.Element : Entity
```

**Other overloads**:

```swift
@MainActor
@preconcurrency func replaceAll(_ children: [Entity], preservingWorldTransforms: Bool = false)
```

## Parameters

- `children`: The list of the new children.
- `preservingWorldTransforms`: `true` to preserve the world transform. `false` to preserve the relative transform. (Use `true` if the entities should keep its effective location and size in the scene!)

## See Also

### Replacing entities
- [func replaceAll([Entity], preservingWorldTransforms: Bool)](./replaceall%28_,preservingworldtransforms%29-4mgff.md)
  Removes all children from this entity and adds the specified list of entities as the new children.
- [func replaceAll<S>(S)](./replaceall%28_%29.md)
  Removes all children from this entity and adds the specified list of entities as the new children.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/entity/childcollection/replaceall(_:preservingworldtransforms:)-1vwk4)*