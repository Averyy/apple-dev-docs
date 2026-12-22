# init(components:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates an entity with one or multiple components.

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
@preconcurrency convenience init<each T>(components: repeat each T) where repeat each T : Component
```

**Other overloads**:

```swift
@MainActor
@preconcurrency convenience init(components: [any Component])
```

## Discussion

The components you specify in this initializer override any default components of the same type that RealityKit creates the entity with, such as [`Transform`](../transform.md).

For example, you can use this initializer to create an entity that has a [`SpotLightComponent`](../spotlightcomponent.md):

```swift
let spotlightEntity = Entity(components: SpotLightComponent())
```

You can also create an entity with multiple initial components, such as a [`ModelComponent`](../modelcomponent.md) and a [`Transform`](../transform.md):

```swift
let sphereEntity = Entity(
    components: ModelComponent(mesh: .generateBox(size: 1), materials: []),
                Transform(translation: [0, 0.5, 0])
)
```

> **Note**: You can change any of the entity’s components at any time by modifying the entity’s [`components`](./components.md) set.

## Parameters

- `components`: A comma-delimited list of components to add to the entity.

## See Also

### Creating an entity
- [init()](./init%28%29.md)
  Creates a new entity.
- [convenience init(components: [any Component])](./init%28components%29-1lmhe.md)
  Creates an entity with multiple components.
- [func clone(recursive: Bool) -> Self](./clone%28recursive%29.md)
  Duplicates an entity to create a new entity.
- [func didClone(from: Entity)](./didclone%28from%29.md)
  Tells a newly cloned entity that cloning is complete.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/entity/init(components:)-5cxxk)*