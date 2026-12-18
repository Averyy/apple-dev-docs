# PortalComponent.CrossingMode

**Framework**: RealityKit  
**Kind**: enum  
**Role**: Enumeration

Specifies the mode of crossing for a portal.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
enum CrossingMode
```

## Overview

You pass this type to [`crossingMode`](./crossingmode-swift.property.md) to configure the portal component’s crossing feature.

Use [`PortalComponent.CrossingMode.disabled`](./crossingmode-swift.enum/disabled.md) to disallow contents within the portal to cross out of the portal boundary.

Use [`PortalComponent.CrossingMode.plane(_:)`](./crossingmode-swift.enum/plane%28_%29.md) to allow contents within the portal world with a [`PortalCrossingComponent`](../portalcrossingcomponent.md) to cross out of this planar definition of the portal boundary.

Use [`PortalComponent.CrossingMode.volume(_:)`](./crossingmode-swift.enum/volume%28_%29.md) to allow contents to cross using a volumetric box boundary.

## Topics

### Setting the crossing mode
- [PortalComponent.CrossingMode.volume(_:)](./crossingmode-swift.enum/volume%28_%29.md)
  Allows contents within the portal to cross a box-shaped boundary.
### Turning off crossing
- [PortalComponent.CrossingMode.disabled](./crossingmode-swift.enum/disabled.md)
  Disallows contents within the portal to cross out of the portal boundary.
### Crossing a plane
- [PortalComponent.CrossingMode.plane(_:)](./crossingmode-swift.enum/plane%28_%29.md)
  Allows contents within the portal to cross out of the portal along the provided plane.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)

## See Also

### Configuring clipping and crossing
- [var clippingMode: PortalComponent.ClippingMode](./clippingmode-swift.property.md)
  The clipping behavior of the portal component.
- [PortalComponent.ClippingMode](./clippingmode-swift.enum.md)
  Specifies the mode of clipping for a portal.
- [var crossingMode: PortalComponent.CrossingMode](./crossingmode-swift.property.md)
  The crossing behavior of the portal component.
- [PortalComponent.BoundaryMode](./boundarymode.md)
  A combination of clipping and crossing behaviors to apply to a portal boundary.
- [PortalComponent.BoundaryStyle](./boundarystyle.md)
  The shape of a portal’s clipping and crossing boundary.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/portalcomponent/crossingmode-swift.enum)*