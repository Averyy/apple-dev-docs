# SceneUnderstandingComponent.EntityType

**Framework**: RealityKit  
**Kind**: enum  
**Role**: Enumeration

Types of real-world objects that a scene-understanding component models.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 27.0+
- visionOS 1.0+

## Declaration

```swift
enum EntityType
```

## Topics

### Choosing the entity type
- [SceneUnderstandingComponent.EntityType.face](./entitytype-swift.enum/face.md)
  An entity that models a face that the framework detects in the physical environment.
- [SceneUnderstandingComponent.EntityType.meshChunk](./entitytype-swift.enum/meshchunk.md)
  An entity that models the physical shape of the environment within a given cubic region.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)

## See Also

### Managing the component
- [var entityType: SceneUnderstandingComponent.EntityType?](./entitytype-swift.property.md)
  The type of real-world objects that the component models.
- [var origin: SceneUnderstandingComponent.Origin](./origin-swift.property.md)
  The origin that RealityKit creates the component from.
- [SceneUnderstandingComponent.Origin](./origin-swift.enum.md)
  Types of scene-understanding origins this component lives in.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/sceneunderstandingcomponent/entitytype-swift.enum)*