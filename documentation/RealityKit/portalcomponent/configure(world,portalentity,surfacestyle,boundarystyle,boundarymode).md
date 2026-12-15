# configure(world:portalEntity:surfaceStyle:boundaryStyle:boundaryMode:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Type Method

Configures an existing pair of entities as a portal and its target world.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
static func configure(world: Entity, portalEntity: Entity, surfaceStyle: PortalComponent.SurfaceStyle, boundaryStyle: PortalComponent.BoundaryStyle = .infinitePlane(), boundaryMode: PortalComponent.BoundaryMode = .none)
```

## Discussion

This method writes a coordinated set of components onto the two entities you provide. Use it when you already own both entities — for example, when the portal entity holds gestures or other components, or when the world entity is a child of an existing scene.

On the world entity, this method sets:

- [`WorldComponent`](../worldcomponent.md)

On the portal entity, this method sets:

- [`ModelComponent`](../modelcomponent.md) with a flat plane mesh sized by `surfaceStyle`, applied with [`PortalMaterial`](../portalmaterial.md)
- [`PortalComponent`](../portalcomponent.md) with [`clippingMode`](./clippingmode-swift.property.md) and [`crossingMode`](./crossingmode-swift.property.md) configured from `boundaryStyle` and `boundaryMode`

This method replaces any existing [`WorldComponent`](../worldcomponent.md), [`ModelComponent`](../modelcomponent.md), or [`PortalComponent`](../portalcomponent.md) on the entities. Other components on either entity are preserved.

To create both entities at once, use [`makePortal(surfaceStyle:boundaryStyle:boundaryMode:)`](./makeportal%28surfacestyle,boundarystyle,boundarymode%29.md) instead.

## Parameters

- `world`: The entity that contains the portal’s content. Place portal world descendants under this entity.
- `portalEntity`: The entity that displays the portal surface in the host scene.
- `surfaceStyle`: The size of the portal surface mesh.
- `boundaryStyle`: The shape of the clipping and crossing boundary. Defaults to [`infinitePlane()`](./boundarystyle/infiniteplane%28%29.md).
- `boundaryMode`: The combination of clipping and crossing behaviors to enable. Defaults to [`PortalComponent.BoundaryMode.none`](./boundarymode/none.md).

## See Also

### Building a portal
- [PortalComponent.Portal](./portal.md)
  A pair of related entities that make up a configured portal.
- [static func makePortal(surfaceStyle: PortalComponent.SurfaceStyle, boundaryStyle: PortalComponent.BoundaryStyle, boundaryMode: PortalComponent.BoundaryMode) -> PortalComponent.Portal](./makeportal%28surfacestyle,boundarystyle,boundarymode%29.md)
  Creates a portal entity and a world entity, and configures them.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/portalcomponent/configure(world:portalentity:surfacestyle:boundarystyle:boundarymode:))*