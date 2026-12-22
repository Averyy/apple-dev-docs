# contents

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

Get the contents of the mesh asset.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 26.0+
- visionOS

## Declaration

```swift
@MainActor
@preconcurrency var contents: MeshResource.Contents { get }
```

## See Also

### Accessing resource data
- [MeshResource.Contents](./contents-swift.struct.md)
  Value of the contents of the resource.
- [MeshResource.Model](./model.md)
  A model consists of a list of parts.
- [MeshResource.Part](./part.md)
  A part of a model consisting of a single material.
- [MeshResource.Instance](./instance.md)
  An object that transforms a model to a location.
- [MeshResource.Skeleton](./skeleton.md)
  A skeleton consists of a hierarchy of joints. Each joint defines a coordinate space. Portions of a model may be thought of as having a position in a joint’s local space.
- [MeshResource.JointInfluences](./jointinfluences.md)
  A buffer of vertex-joint influences which bind the mesh part’s vertices to a skeleton via a skinning deformation.
- [func meshPartIndex(modelID: String, partID: String) -> Int?](./meshpartindex%28modelid,partid%29.md)
  Get the mesh part index for a given model and part identifier.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/meshresource/contents-swift.property)*