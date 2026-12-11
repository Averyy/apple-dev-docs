# ClothVolumeShape

**Framework**: RealityKit  
**Kind**: enum  
**Role**: Enumeration

Shape suitable for use as a volume.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
enum ClothVolumeShape
```

## Topics

### Specifying the volume shape
- [ClothVolumeShape.box(_:)](./clothvolumeshape/box%28_%29.md)
  A box volume shape.
- [case roundedBox(ClothRoundedBoxShape)](./clothvolumeshape/roundedbox%28_%29.md)
  A rounded box volume shape.
- [case sphere(ClothSphereShape)](./clothvolumeshape/sphere%28_%29.md)
  A sphere volume shape.
- [case capsule(ClothCapsuleShape)](./clothvolumeshape/capsule%28_%29.md)
  A capsule volume shape.
- [case plane(ClothPlaneShape)](./clothvolumeshape/plane%28_%29.md)
  A plane volume shape.

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Cloth shapes
- [struct ClothMeshShape](./clothmeshshape.md)
  Shape representing a mesh with a configurable inflation bias.
- [struct ClothPlaneShape](./clothplaneshape.md)
  Shape representing an infinite plane that encloses one half of the world.
- [struct ClothBoxShape](./clothboxshape.md)
  Shape representing a box.
- [struct ClothRoundedBoxShape](./clothroundedboxshape.md)
  Shape representing a box with rounded edges.
- [struct ClothSphereShape](./clothsphereshape.md)
  Shape representing a sphere.
- [struct ClothCapsuleShape](./clothcapsuleshape.md)
  Shape representing a capsule (full height is `height + 2 * radius`).


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothvolumeshape)*