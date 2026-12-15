# PortalComponent.SurfaceStyle

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

The size of the flat plane mesh that RealityKit generates for a portal.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct SurfaceStyle
```

## Overview

The factory entry points [`makePortal(surfaceStyle:boundaryStyle:boundaryMode:)`](./makeportal%28surfacestyle,boundarystyle,boundarymode%29.md) and [`configure(world:portalEntity:surfaceStyle:boundaryStyle:boundaryMode:)`](./configure%28world,portalentity,surfacestyle,boundarystyle,boundarymode%29.md) use this value to build a [`ModelComponent`](../modelcomponent.md) whose mesh is a plane on the entity’s local XY plane, centered at the entity’s origin.

The portal mesh size is independent of the clipping or crossing boundary, which you configure with [`PortalComponent.BoundaryStyle`](./boundarystyle.md).

## Topics

### Initializers
- [init(width: Float, height: Float)](./surfacestyle/init%28width,height%29.md)
  Creates a surface style with the given width and height in meters.
### Instance Properties
- [var height: Float](./surfacestyle/height.md)
  The height of the portal mesh, in meters, along the entity’s local Y axis.
- [var width: Float](./surfacestyle/width.md)
  The width of the portal mesh, in meters, along the entity’s local X axis.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Defining the portal plane
- [PortalComponent.Plane](./plane.md)
  A representation of a portal as an infinite plane.
- [PortalComponent.ClippingPlane](./clippingplane-swift.struct.md)
  A representation of a portal as an infinite plane.
- [var clippingPlane: PortalComponent.ClippingPlane?](./clippingplane-swift.property.md)
  The clipping plane of the portal, in the entity’s local coordinates.
- [PortalComponent.Options](./options.md)
  Options to toggle the portal features on and off.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/portalcomponent/surfacestyle)*