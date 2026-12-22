# meshPartIndex(modelID:partID:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Get the mesh part index for a given model and part identifier.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 26.0+
- visionOS 26.0+

## Declaration

```swift
@MainActor
@preconcurrency func meshPartIndex(modelID: String, partID: String) -> Int?
```

## Discussion

You can use this to resolve string names to part indices for use in [`MeshInstancesComponent`](../meshinstancescomponent.md).

## See Also

### Accessing resource data
- [var contents: MeshResource.Contents](./contents-swift.property.md)
  Get the contents of the mesh asset.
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


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/meshresource/meshpartindex(modelid:partid:))*