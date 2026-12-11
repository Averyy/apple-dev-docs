# init(from:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a cloth mesh resource from a rendering mesh resource.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
@MainActor
convenience init(from mesh: MeshResource) throws
```

## Discussion

Generates a cloth mesh from a rendering mesh without remeshing. No remeshing is performed. In other words, the resulting [`ClothMeshResource`](../clothmeshresource.md) will match exactly the original [`MeshResource`](../meshresource.md).

- from: The [`MeshResource`](../meshresource.md) to generate a [`ClothMeshResource`](../clothmeshresource.md) from.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothmeshresource/init(from:))*