# init(from:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a reverb mesh resource from a list of mesh descriptors.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
convenience init(from descriptors: [MeshDescriptor]) throws
```

**Other overloads**:

```swift
@MainActor
convenience init(from mesh: MeshResource) throws
```

## Parameters

- `descriptors`: The mesh descriptors to combine into a single reverb mesh.

## See Also

### Creating a custom mesh
- [convenience init(positions: [SIMD3<Float>], triangleIndices: [UInt32], materials: [UInt32]) throws](./init%28positions,triangleindices,materials%29.md)
  Creates a reverb mesh resource from a list of positions, triangle indices, and material indices.
- [convenience init(from: MeshResource) throws](./init%28from%29-7ebm8.md)
  Creates a reverb mesh resource from a mesh resource.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/reverbmeshresource/init(from:)-4gz03)*