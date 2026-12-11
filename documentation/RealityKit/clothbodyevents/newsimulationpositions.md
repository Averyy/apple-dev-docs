# ClothBodyEvents.NewSimulationPositions

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

An event type that a cloth body publishes (before simulation update) when its new positions are available.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct NewSimulationPositions
```

## Overview

This event should be treated as having a non-escapable lifetime. Some of its data is no longer available after its lifetime has ended.

## Topics

### Accessing local space positions
- [func withLocalSpacePositions<Result>((Span<SIMD3<Float>>) -> Result) -> Result](./newsimulationpositions/withlocalspacepositions%28_%29.md)
  Provides access to the new simulation positions of the body’s particles, in local space.
### Accessing simulation space positions
- [func withSimulationSpacePositions<Result>((Span<SIMD3<Float>>) -> Result) -> Result](./newsimulationpositions/withsimulationspacepositions%28_%29.md)
  Provides access to the new simulation positions of the body’s particles, in simulation space.
### Identifying the event source
- [let bodyEntity: Entity](./newsimulationpositions/bodyentity.md)
  The entity that has the body component that this event originates from.
- [let updateCount: UInt64](./newsimulationpositions/updatecount.md)
  The simulation update that this event originates from.

## Relationships

### Conforms To
- [Event](../event.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothbodyevents/newsimulationpositions)*