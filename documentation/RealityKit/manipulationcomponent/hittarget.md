# ManipulationComponent.HitTarget

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

A component that redirects input to a different entity with a `ManipulationComponent`.

**Availability**:
- visionOS 26.0+

## Declaration

```swift
struct HitTarget
```

## Overview

Add this component to an entity and set `redirectedEntity` to another entity that should activate when interaction occurs on the entity with the `HitTarget` component:

```swift
// Configure an entity for interaction.
entityToMove.components.set(ManipulationComponent())

// Create a component redirecting input to `entityToMove`.
let targetComponent = ManipulationComponent.HitTarget(redirectedEntity: entityToMove)

// Apply it to another entity. Now when input occurs on `proxyTarget`,
// the interaction on `entityToMove` will trigger.
proxyTarget.components.set(targetComponent)
```

## Topics

### Initializers
- [init(redirectedEntity: Entity?)](./hittarget/init%28redirectedentity%29.md)
  Initialize a `HitTarget` component redirecting to an entity that has a `ManipulationComponent`.
### Instance Properties
- [var redirectedEntity: Entity?](./hittarget/redirectedentity.md)
  The entity to redirect the interaction to.

## Relationships

### Conforms To
- [Component](../component.md)

## See Also

### Supporting types
- [ManipulationComponent.AudioConfiguration](./audioconfiguration-swift.struct.md)
  A configuration for audio playback during an interaction.
- [ManipulationComponent.Dynamics](./dynamics-swift.struct.md)
  Settings that allow customization of the interaction behavior per target.
- [ManipulationComponent.InputDevice](./inputdevice.md)
  Describes an input device like a hand or a trackpad.
- [ManipulationComponent.ReleaseBehavior](./releasebehavior-swift.struct.md)
  A behavior describing the path the object takes when it’s released after an interaction.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/manipulationcomponent/hittarget)*