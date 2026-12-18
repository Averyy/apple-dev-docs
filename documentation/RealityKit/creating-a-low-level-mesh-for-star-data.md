# Creating a low-level mesh for star data

**Framework**: RealityKit  
**Role**: Sample Code  
**Download**: [SpatialDataVisualizer.zip](https://docs-assets.developer.apple.com/published/097346e2395e/SpatialDataVisualizer.zip)

Define a custom vertex layout and populate a low-level mesh so RealityKit renders each data point as an individual GPU primitive.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- Xcode 27.0+

## Overview

Rendering millions of discrete data points as a conventional triangle mesh wastes memory on index topology the app never uses. A [`LowLevelMesh`](./lowlevelmesh.md) class sidesteps that overhead by giving the sample a vertex buffer the sample writes directly and a point topology that treats each vertex as a standalone primitive. It defines custom vertex structures that map directly to GPU memory, providing precise control over what data each point carries. The sample includes the position, color, magnitude, and motion vectors that the visualization needs. A low-level mesh provides a convenient and flexible interface to maximize both rendering frame rate and the quantity of representable data.

To use `LowLevelMesh` for a dataset, the sample describes the data as a Swift structure whose properties map to [`LowLevelMesh.VertexSemantic`](./lowlevelmesh/vertexsemantic.md) values. Position and color use their dedicated semantics. Anything else — velocity vectors, brightness, alternate colors — rides on the `.uv2`, `.uv3`, and `.uv4` semantics where the sample’s [`ShaderGraphMaterial`](./shadergraphmaterial.md) can read it.

Generally, apps use `uv` mapping for texturing models — where `u` and `v` are the horizontal and vertical axes, respectively — to avoid confusion with the model’s `x`, `y`, and `z` axes. Instead of textures the sample uses the `uv` channels as a way of providing per-point data to the shader graph attached to the mesh. A matching [`LowLevelMesh.Layout`](./lowlevelmesh/layout.md) tells the mesh how those attributes sit in memory, and a [`LowLevelMesh.Descriptor`](./lowlevelmesh/descriptor-swift.struct.md) packages them for construction.

When the descriptor is in place, the sample sizes the mesh to the dataset and fills the buffer within the [`withUnsafeMutableBytes(_:)`](./lowlevelbuffer/withunsafemutablebytes%28_%29.md) closure avoids unnecessary memory invalidation overhead. The sections that follow walk through the vertex layout and the loop that populates it for the Gaia visualization.

> **Note**: The data this sample relies on is available for public use under the European Space Agency’s [Gaia Data License](https://www.cosmos.esa.int/web/gaia-users/license).

## Create a low-level mesh

To render stars efficiently, the sample uses a custom vertex structure to describe the data layout for [`LowLevelMesh`](./lowlevelmesh.md). This structure maps stellar data to rendering attributes, with each vertex representing a single star. The mesh supports point topology, where RealityKit renders each point individually without triangle connectivity.

The following code shows the vertex structure for stellar data:

```swift
/// The low-level mesh vertex descriptor object for stellar data.
///
/// A mapping between stellar data and its rendering with `LowLevelMesh`.
struct StarVertex {
```

The `StarVertex` structure contains the data the sample provided to the `LowLevelMesh`:

```swift
    /// The three-dimensional Cartesian coordinate position of the star in relation to the Sun.
    var position: SIMD3<Float> = .zero

    /// The color of the star derived from temperature.
    var color: UInt32 = .zero

    /// The three-dimensional speed and direction of stellar motion.
    var velocity: SIMD3<Float> = .zero

    /// The stellar brightness.
    var magnitude: Float = 0.0

    /// A color that represents the stellar velocity relative to the Sun: red for receding, blue for approaching, and white for neutral.
    var dopplerColor: UInt32 = .zero
```

Each property in `StarVertex` maps to a rendering attribute through an entry in the `vertexAttributes` array. Each entry’s `semantic` value (of type [`LowLevelMesh.VertexSemantic`](./lowlevelmesh/vertexsemantic.md)) tells RealityKit how to interpret that data. The position uses the standard `.position` semantic, while color uses `.color`. The sample expresses custom semantics with the `.uv` variants. Typically, apps provide texture mapping content where `u` and `v` represent the axes of the texture because `x`, `y`, and `z` are already used by the model’s axes. For custom data like velocity, magnitude, and Doppler color, the sample uses UV semantics (`.uv2`, `.uv3`, `.uv4` respectively) accessible by the sample’s [`ShaderGraphMaterial`](./shadergraphmaterial.md).

```swift
    /// A low-level attribute description of the meaning, format, and memory offset for each property in the structure.
    static let vertexAttributes: [LowLevelMesh.Attribute] = [
        LowLevelMesh.Attribute(semantic: .position, format: .float3, offset: MemoryLayout<Self>.offset(of: \.position)!),
        LowLevelMesh.Attribute(semantic: .color, format: .uchar4Normalized_bgra, offset: MemoryLayout<Self>.offset(of: \.color)!),
        LowLevelMesh.Attribute(semantic: .uv2, format: .float3, offset: MemoryLayout<Self>.offset(of: \.velocity)!),
        LowLevelMesh.Attribute(semantic: .uv3, format: .float, offset: MemoryLayout<Self>.offset(of: \.magnitude)!),
        LowLevelMesh.Attribute(semantic: .uv4, format: .uchar4Normalized_bgra, offset: MemoryLayout<Self>.offset(of: \.dopplerColor)!)
    ]
```

The [`LowLevelMesh.Layout`](./lowlevelmesh/layout.md) `vertexLayouts` array signals how `LowLevelMesh` references the attribute buffers. The buffer is an array of interleaved `StarVertex` values that starts at the beginning of the buffer. On initialization, the sample provides a `bufferIndex` of `0`, a `bufferOffset` of `0` (default parameter value), and a stride the size of `StarVertex`. This indicates that the first `StarVertex` instance is located at the beginning of the buffer, that the mesh interprets each instance’s data starting at its first byte, and that the next instance is one `StarVertex` worth of bytes away in memory.

```swift
    /// A low-level description of the memory size of the structure.
    static let vertexLayouts: [LowLevelMesh.Layout] = [
        LowLevelMesh.Layout(bufferIndex: 0, bufferStride: MemoryLayout<Self>.stride)
    ]
```

The `StarVertex` structure then provides a [`LowLevelMesh.Descriptor`](./lowlevelmesh/descriptor-swift.struct.md) `descriptor` property, packaging up the vertex attributes and layouts:

```swift
    /// A full description of the low-level attributes of the structure.
    static var descriptor: LowLevelMesh.Descriptor {
        var desc = LowLevelMesh.Descriptor()
        desc.vertexAttributes = StarVertex.vertexAttributes
        desc.vertexLayouts = StarVertex.vertexLayouts
        desc.indexType = .uint32
        return desc
    }
}
```

## Add data to the mesh

For each data file loaded, the sample creates a new [`LowLevelMesh`](./lowlevelmesh.md) and populates it with star data. It creates a descriptor with enough capacity for all stars based on star count, then uses [`withUnsafeMutableBytes(_:)`](./lowlevelbuffer/withunsafemutablebytes%28_%29.md) to fill the vertex buffer directly. This direct memory access provides the best performance for large datasets.

The following code creates and populates a low-level mesh:

```swift
    private func addMeshEntity(from data: StarVertexData) {
        // Create a `StarVertex` descriptor with enough capacity for every star.
        var desc = StarVertex.descriptor
        desc.vertexCapacity = data.positions.count
        desc.indexCapacity = data.positions.count

        do {
            // Create a `LowLevelMesh` with the descriptor and add a `StarVertex` with the stellar attribute
            // data to the low-level mesh for every star.
            let lowLevelMesh = try LowLevelMesh(descriptor: desc)

            lowLevelMesh.withUnsafeMutableBytes(bufferIndex: 0) { rawBytes in
                let vertices = rawBytes.bindMemory(to: StarVertex.self)

                // Prefer looping over data within the `withUnsafeMutableBytes` closure to avoid performance overhead.
                for (index, position) in data.positions.enumerated() {
                    vertices[index] = StarVertex(position: position,
                                                 color: data.starColors[index],
                                                 velocity: data.velocities[index],
                                                 magnitude: data.magnitudes[index],
                                                 dopplerColor: data.dopplerColors[index])
                }
            }
```

The `StarVertex` structure uses the [`MTLPrimitiveType.point`](../Metal/mtlprimitivetype/point.md) topology. This means each point primitive corresponds one-to-one with a star vertex and index.

```swift
            // Update the geometry index buffer with one index per `.point` topology vertex.
            lowLevelMesh.withUnsafeMutableIndices { rawIndices in
                let indices = rawIndices.bindMemory(to: UInt32.self)

                for index in data.positions.indices {
                    indices[index] = UInt32(index)
                }
            }

            // Add a low-level mesh part with `.point` topology.
            let meshBounds = BoundingBox(min: [-10, -10, -10], max: [10, 10, 10])
            lowLevelMesh.parts.replaceAll([
                LowLevelMesh.Part(
                    indexCount: data.positions.count,
                    topology: .point,
                    bounds: meshBounds
                )
            ])

            // Create a mesh resource from the low-level mesh.
            let meshResource = try MeshResource(from: lowLevelMesh)

            if var mutableStarMaterial = starMaterial {
                // Update the material with the current animating state.
                try mutableStarMaterial.setParameter(name: "animating", value: .bool(false))

                // Add the low-level mesh resource to the containing model with the updated material.
                model.addChild(ModelEntity(mesh: meshResource, materials: [mutableStarMaterial]))
            }
        } catch {
            ...
        }
    }
```

Perform all data population within the `withUnsafeMutableBytes` closure to avoid performance overhead. After filling the vertex data, setup the indices — one per star because each vertex represents a single point. The app uses a mesh part with `.point` topology, which tells RealityKit to render each vertex as an individual point rather than connecting them into triangles.

After converting the [`LowLevelMesh`](./lowlevelmesh.md) to a [`MeshResource`](./meshresource.md), add it to a [`ModelEntity`](./modelentity.md) with a custom material. The entity then becomes part of the scene hierarchy, ready for rendering.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/creating-a-low-level-mesh-for-star-data)*