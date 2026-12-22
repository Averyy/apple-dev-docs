# init(from:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a reverb mesh resource from a mesh resource.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
@MainActor
convenience init(from mesh: MeshResource) throws
```

**Other overloads**:

```swift
convenience init(from descriptors: [MeshDescriptor]) throws
```

## Discussion

Use this initializer to convert visual or physics geometry you already have into acoustic geometry, without duplicating the data:

```swift
let reverbMesh = try ReverbMeshResource(from: myVisualMesh)
```

## Parameters

- `mesh`: The mesh resource to convert into a reverb mesh.

## See Also

### Creating a custom mesh
- [convenience init(positions: [SIMD3<Float>], triangleIndices: [UInt32], materials: [UInt32]) throws](./init%28positions,triangleindices,materials%29.md)
  Creates a reverb mesh resource from a list of positions, triangle indices, and material indices.
- [convenience init(from: [MeshDescriptor]) throws](./init%28from%29-4gz03.md)
  Creates a reverb mesh resource from a list of mesh descriptors.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/reverbmeshresource/init(from:)-7ebm8)*