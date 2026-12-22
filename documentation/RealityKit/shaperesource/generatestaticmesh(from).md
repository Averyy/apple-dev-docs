# generateStaticMesh(from:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Type Method

Creates a static collision mesh from a mesh resource.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
@MainActor
@preconcurrency static func generateStaticMesh(from mesh: MeshResource) async throws -> ShapeResource
```

**Other overloads**:

```swift
nonisolated
static func generateStaticMesh(from meshAnchor: ARMeshAnchor) async throws -> ShapeResource
```

```swift
nonisolated
static func generateStaticMesh(from meshAnchor: MeshAnchor) async throws -> ShapeResource
```

## Discussion

You can use only the physics body mode [`PhysicsBodyMode.static`](../physicsbodymode/static.md) and the collision component mode [`CollisionComponent.Mode.default`](../collisioncomponent/mode-swift.enum/default.md) with this shape.

The code example below assumes calling this method from a synchronous block:

```swift
// Use a low-priority task because generating collision meshes can take a while.
let myShapeTask = Task(priority: .low) {
    let meshResource = await MeshResource(
        shape: .generateBox(size: [5, 5, 5])
    )

    guard let shape = try? await ShapeResource.generateStaticMesh(
        from: meshResource
    ) else { return }

    // You can use the `ShapeResource` to make a
    // `CollisionComponent`, and add that to an entity.
    // Run this from the main thread.
    await MainActor.run {
        let entity = Entity()
        let collision = CollisionComponent(shapes: [shape])
        entity.components.set(collision)

        // Note that you can't set `mode` to `.dynamic`.
        // This only supports `.static`.
        let physicsBody = PhysicsBodyComponent(
            massProperties: .default,
            material: nil,
            mode: .static
        )
        entity.components.set(physicsBody)
        // ...
    }
}
```

## Parameters

- `mesh`: The mesh resource for generating the collision shape.

## See Also

### Generating static meshes
- [static func generateStaticMesh(positions: [SIMD3<Float>], faceIndices: [UInt16]) async throws -> ShapeResource](./generatestaticmesh%28positions,faceindices%29.md)
  Creates a static collision mesh from an array of vertex positions and face indices.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shaperesource/generatestaticmesh(from:))*