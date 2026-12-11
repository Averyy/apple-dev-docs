# materials

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

A collection of materials that cloth colliders and cloth bodies can use in this simulation.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var materials: ClothSimulationComponent.MaterialCollection
```

## Discussion

Cloth bodies and colliders can refer to these materials by specifying the material name via [`materialNames`](../clothbodycomponent/materialnames.md) and [`materialNames`](../clothcollidercomponent/materialnames.md).

## See Also

### Assigning materials
- [ClothSimulationComponent.MaterialCollection](./materialcollection.md)
  A collection of materials.
- [ClothSimulationComponent.Material](./material.md)
  A material that represents a cloth body or collider material.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothsimulationcomponent/materials)*