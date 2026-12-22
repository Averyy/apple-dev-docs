# init(components:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates an entity with multiple components.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS
- visionOS 1.0+

## Declaration

```swift
@MainActor
@preconcurrency convenience init(components: [any Component])
```

**Other overloads**:

```swift
@MainActor
@preconcurrency convenience init<each T>(components: repeat each T) where repeat each T : Component
```

## Discussion

This initializer adds the contents of `components` to the new [`Entity`](../entity.md). The components you specify in this initializer override any default components of the same type that RealityKit creates the entity with, such as [`Transform`](../transform.md).

For example, you can use this initializer to create an entity that anchors to the floor, displays a 1x1x1m box, and has a y-position of 0.5:

```swift
let floorCubeComponents = [
    AnchoringComponent(.plane(.horizontal, classification: .floor, minimumBounds: [1, 1])),
    ModelComponent(mesh: .generateBox(size: 1), materials: []),
    Transform(translation: [0, 0.5, 0])
]

let floorCubeEntity = Entity(components: floorCubeComponents)
```

> **Note**: You can change any of the entity’s components at any time by modifying the entity’s [`components`](./components.md) set.

## Parameters

- `components`: The components to add to the entity.

## See Also

### Creating an entity
- [init()](./init%28%29.md)
  Creates a new entity.
- [convenience init<each T>(components: repeat each T)](./init%28components%29-5cxxk.md)
  Creates an entity with one or multiple components.
- [func clone(recursive: Bool) -> Self](./clone%28recursive%29.md)
  Duplicates an entity to create a new entity.
- [func didClone(from: Entity)](./didclone%28from%29.md)
  Tells a newly cloned entity that cloning is complete.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/entity/init(components:)-1lmhe)*