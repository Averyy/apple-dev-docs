# ClothColliderEvents.NewBodyCollisions

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

An event type that a cloth collider publishes (before simulation update) when cloth bodies collide with it.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct NewBodyCollisions
```

## Overview

This event should be treated as having a non-escapable lifetime. Some of its data is no longer available after its lifetime has ended.

## Topics

### Accessing collision data
- [func withCollisions<Result>((Span<ClothColliderEvents.NewBodyCollisions.Collision>) -> Result) -> Result](./newbodycollisions/withcollisions%28_%29.md)
  Provides access to the collisions with cloth bodies that took place.
- [ClothColliderEvents.NewBodyCollisions.Collision](./newbodycollisions/collision.md)
  A collision with a cloth body.
### Identifying the event
- [let colliderEntity: Entity](./newbodycollisions/colliderentity.md)
  The entity that has the collider component that this event originates from.
- [let updateCount: UInt64](./newbodycollisions/updatecount.md)
  The simulation update that this event originates from.

## Relationships

### Conforms To
- [Event](../event.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothcolliderevents/newbodycollisions)*