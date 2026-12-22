# init(shapes:mode:filter:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a collision component with the given collision shape, mode, and filter parameters.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 26.0+
- visionOS

## Declaration

```swift
init(shapes: [ShapeResource], mode: CollisionComponent.Mode = .default, filter: CollisionFilter = .default)
```

## Parameters

- `shapes`: The collection of shapes that collectively define the outer dimensions of the associated entity for the purposes of collision detection.
- `mode`: The mode of the collision component.
- `filter`: A filter that limits the other entities with which the entity can collide.

## See Also

### Creating the collision component
- [init(shapes: [ShapeResource], mode: CollisionComponent.Mode, collisionOptions: CollisionComponent.CollisionOptions, filter: CollisionFilter)](./init%28shapes,mode,collisionoptions,filter%29.md)
- [init(shapes: [ShapeResource], isStatic: Bool, filter: CollisionFilter)](./init%28shapes,isstatic,filter%29.md)
  Creates a collision component.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/collisioncomponent/init(shapes:mode:filter:))*