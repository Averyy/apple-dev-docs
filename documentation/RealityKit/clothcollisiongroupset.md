# ClothCollisionGroupSet

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

`ClothCollisionGroupSet` is the basis for the `ClothCollisionFilter` and should not be used separately.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
struct ClothCollisionGroupSet
```

## Topics

### Creating a group set
- [init(groups: [Int])](./clothcollisiongroupset/init%28groups%29.md)
  Creates a collision group set from an array of numbered groups.
- [init(rawValue: UInt32)](./clothcollisiongroupset/init%28rawvalue%29.md)
  Creates a collision group set from a raw bitmask value.
### Accessing default groups
- [static let all: ClothCollisionGroupSet](./clothcollisiongroupset/all.md)
  Option that includes all groups.
- [static let defaultBodies: ClothCollisionGroupSet](./clothcollisiongroupset/defaultbodies.md)
  Default option reserved for cloth bodies.
- [static let defaultColliders: ClothCollisionGroupSet](./clothcollisiongroupset/defaultcolliders.md)
  Default option reserved for colliders.
### Accessing the raw value
- [var rawValue: UInt32](./clothcollisiongroupset/rawvalue.md)
  The raw bitmask value of the set, where each set bit represents a group between 1 and 32.

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)
- [ExpressibleByArrayLiteral](../Swift/expressiblebyarrayliteral.md)
- [OptionSet](../Swift/optionset.md)
- [RawRepresentable](../Swift/rawrepresentable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)
- [SetAlgebra](../Swift/setalgebra.md)

## See Also

### Collision
- [struct ClothColliderComponent](./clothcollidercomponent.md)
  A component that adds a cloth-compatible collider to an entity.
- [enum ClothColliderShape](./clothcollidershape.md)
  Shape suitable for use as a collider.
- [struct ClothColliderMaterial](./clothcollidermaterial.md)
  A struct that represents a collider’s material.
- [struct ClothCollisionFilter](./clothcollisionfilter.md)
  Defines the collision groups for a body or collider and the mask for one-way collisions.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothcollisiongroupset)*