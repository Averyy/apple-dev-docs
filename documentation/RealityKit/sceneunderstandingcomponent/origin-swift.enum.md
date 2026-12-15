# SceneUnderstandingComponent.Origin

**Framework**: RealityKit  
**Kind**: enum  
**Role**: Enumeration

Types of scene-understanding origins this component lives in.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 27.0+
- visionOS 1.0+

## Declaration

```swift
enum Origin
```

## Topics

### Enumeration Cases
- [SceneUnderstandingComponent.Origin.system](./origin-swift.enum/system.md)
  A scene-understanding component that is owned and created by the system. Component of this origin type will model an object in real world environment.
- [SceneUnderstandingComponent.Origin.user](./origin-swift.enum/user.md)
  A scene-understanding component that is owned and created by the developer. Component of this origin type will model an object in virtual environment.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)

## See Also

### Managing the component
- [var entityType: SceneUnderstandingComponent.EntityType?](./entitytype-swift.property.md)
  The type of real-world objects that the component models.
- [SceneUnderstandingComponent.EntityType](./entitytype-swift.enum.md)
  Types of real-world objects that a scene-understanding component models.
- [var origin: SceneUnderstandingComponent.Origin](./origin-swift.property.md)
  The origin that RealityKit creates the component from.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/sceneunderstandingcomponent/origin-swift.enum)*