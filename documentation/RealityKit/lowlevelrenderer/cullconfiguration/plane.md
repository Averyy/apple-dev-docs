# LowLevelRenderer.CullConfiguration.Plane

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

An infinite directed plane used to cull mesh instances.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
@frozen
struct Plane
```

## Overview

Each plane has an outward normal that points away from the visible region. An instance is culled when its mesh part bounds lie entirely on the outward side of the plane.

## Topics

### Creating a plane
- [init(position: SIMD3<Float>, direction: SIMD3<Float>)](./plane/init%28position,direction%29.md)
  Creates a plane from a point on the plane and an outward normal direction.
- [init(position0: SIMD3<Float>, position1: SIMD3<Float>, position2: SIMD3<Float>)](./plane/init%28position0,position1,position2%29.md)
  Creates a plane from three positions.

## Relationships

### Conforms To
- [BitwiseCopyable](../../../Swift/bitwisecopyable.md)
- [Copyable](../../../Swift/copyable.md)
- [Sendable](../../../Swift/sendable.md)
- [SendableMetatype](../../../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/cullconfiguration/plane)*