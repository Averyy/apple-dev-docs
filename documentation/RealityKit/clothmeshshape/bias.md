# bias

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The distance by which the vertices are extended outwards along the direction of their normals.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var bias: Float
```

## Discussion

This can be used to make a mesh collider slightly larger than its visual counterpart in order to avoid z-fighting.

## See Also

### Configuring the mesh shape
- [var mesh: ClothMeshResource](./mesh.md)
  The mesh resource that this shape is based off.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothmeshshape/bias)*