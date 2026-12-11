# ClothSphereShape

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

Shape representing a sphere.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct ClothSphereShape
```

## Topics

### Creating a sphere shape
- [init(radius: Float)](./clothsphereshape/init%28radius%29.md)
  Creates a sphere shape with the given radius.
### Configuring the sphere
- [var radius: Float](./clothsphereshape/radius.md)
  The radius of the sphere.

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
- [struct ClothCapsuleShape](./clothcapsuleshape.md)
  Shape representing a capsule (full height is `height + 2 * radius`).
- [enum ClothVolumeShape](./clothvolumeshape.md)
  Shape suitable for use as a volume.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothsphereshape)*