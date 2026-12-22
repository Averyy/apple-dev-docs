# ReverbMeshResource

**Framework**: RealityKit  
**Kind**: class  
**Role**: Class

A high-level representation of a collection of vertices and edges that define a shape used for simulating reverb.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final class ReverbMeshResource
```

## Overview

Use a `ReverbMeshResource` to describe the acoustic geometry of your scene. Create one from geometric primitives, custom vertex data, or an existing [`MeshResource`](./meshresource.md):

```swift
// From a geometric primitive:
let room = ReverbMeshResource.shoebox(size: [4, 3, 5])

// From custom vertex data:
let mesh = try ReverbMeshResource(
    positions: myPositions,
    triangleIndices: myIndices,
    materials: perFaceMaterialIndices
)

// From an existing mesh resource:
let mesh = try ReverbMeshResource(from: myVisualMesh)
```

Pair a reverb mesh with [`Audio.Material`](./audio/material.md) values and set a [`ReverbComponent`](./reverbcomponent.md) on an entity to activate simulated reverb:

```swift
let reverb: Reverb = .simulated(mesh: room, materials: [.concrete, .carpet])
entity.components.set(ReverbComponent(reverb: reverb))
```

> **Note**: Reverb meshes perform best with fewer than 1000 polygons.

## Topics

### Creating standard room shapes
- [static func shoebox(size: SIMD3<Float>) -> Self](./reverbmeshresource/shoebox%28size%29.md)
  Creates a box mesh with the vertices positioned such that the bottom surface is at y=0, with faces oriented inward.
- [static func box(size: SIMD3<Float>) -> Self](./reverbmeshresource/box%28size%29.md)
  Creates a box mesh with vertices positioned such that the origin is at the center, with faces oriented outward.
- [static func plane(width: Float, depth: Float) -> Self](./reverbmeshresource/plane%28width,depth%29.md)
  Creates a new rectangle reverb mesh with the specified dimensions in the entity’s xz-plane.
### Creating a custom mesh
- [convenience init(positions: [SIMD3<Float>], triangleIndices: [UInt32], materials: [UInt32]) throws](./reverbmeshresource/init%28positions,triangleindices,materials%29.md)
  Creates a reverb mesh resource from a list of positions, triangle indices, and material indices.
- [convenience init(from: [MeshDescriptor]) throws](./reverbmeshresource/init%28from%29-4gz03.md)
  Creates a reverb mesh resource from a list of mesh descriptors.
- [convenience init(from: MeshResource) throws](./reverbmeshresource/init%28from%29-7ebm8.md)
  Creates a reverb mesh resource from a mesh resource.
### Initializers
- [convenience(from:)](./reverbmeshresource/init%28from%29.md)
  Creates a reverb mesh resource from a mesh resource.

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [Resource](./resource.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Acoustics and group playback
- [class AudioPlaybackGroupController](./audioplaybackgroupcontroller.md)
  A controller that manages synchronized playback for a group of audio resources.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/reverbmeshresource)*