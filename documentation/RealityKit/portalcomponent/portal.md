# PortalComponent.Portal

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

A pair of related entities that make up a configured portal.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct Portal
```

## Overview

[`makePortal(surfaceStyle:boundaryStyle:boundaryMode:)`](./makeportal%28surfacestyle,boundarystyle,boundarymode%29.md) returns this value. You’re responsible for adding both entities to your scene.

## Topics

### Instance Properties
- [let portalEntity: Entity](./portal/portalentity.md)
  The entity that has the portal surface mesh, [`PortalMaterial`](../portalmaterial.md), and [`PortalComponent`](../portalcomponent.md).
- [let worldEntity: Entity](./portal/worldentity.md)
  The entity that has [`WorldComponent`](../worldcomponent.md). Add portal world content as descendants of this entity.

## See Also

### Building a portal
- [static func makePortal(surfaceStyle: PortalComponent.SurfaceStyle, boundaryStyle: PortalComponent.BoundaryStyle, boundaryMode: PortalComponent.BoundaryMode) -> PortalComponent.Portal](./makeportal%28surfacestyle,boundarystyle,boundarymode%29.md)
  Creates a portal entity and a world entity, and configures them.
- [static func configure(world: Entity, portalEntity: Entity, surfaceStyle: PortalComponent.SurfaceStyle, boundaryStyle: PortalComponent.BoundaryStyle, boundaryMode: PortalComponent.BoundaryMode)](./configure%28world,portalentity,surfacestyle,boundarystyle,boundarymode%29.md)
  Configures an existing pair of entities as a portal and its target world.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/portalcomponent/portal)*