# init(mesh:meshDraping:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a new cloth body component.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(mesh: ClothMeshResource, meshDraping: ClothPoseResource? = nil)
```

## Discussion

The body component must be attached to an entity that is a descendant of a simulation root (an entity with a [`ClothSimulationComponent`](../clothsimulationcomponent.md)) in order to be active.

## Parameters

- `mesh`: The (simulation) mesh of the cloth body, which defines its at-rest shape.
- `meshDraping`: An optional initial pose for the body.

## See Also

### Creating a cloth body
- [var mesh: ClothMeshResource](./mesh.md)
  The (simulation) mesh of the cloth body that defines the rest pose of the body.
- [var initialMeshDraping: ClothPoseResource?](./initialmeshdraping.md)
  An optional pose that specifies an already draped configuration of the cloth at the start of the simulation.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothbodycomponent/init(mesh:meshdraping:))*