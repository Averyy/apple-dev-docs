# subscript(_:)

**Framework**: RealityKit  
**Kind**: subscript  
**Role**: Instance Subscript

Accesses the material with the given name, returning `nil` if no material with that name exists.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
subscript(name: String) -> ClothSimulationComponent.Material? { get set }
```

## See Also

### Accessing materials
- [subscript(String, ClothBodyMaterial.Type) -> ClothBodyMaterial?](./subscript%28_,_%29-49wu.md)
  Accesses a body material by name, returning `nil` if the name is absent or the material is not a body material.
- [subscript(String, ClothColliderMaterial.Type) -> ClothColliderMaterial?](./subscript%28_,_%29-8ncq4.md)
  Accesses a collider material by name, returning `nil` if the name is absent or the material is not a collider material.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothsimulationcomponent/materialcollection/subscript(_:))*