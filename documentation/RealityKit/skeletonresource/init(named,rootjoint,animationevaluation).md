# init(named:rootJoint:animationEvaluation:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a skeleton resource with the specified name, joint hierarchy, and animation-evaluation data.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
convenience init(named name: String, rootJoint: SkeletonResource.Joint, animationEvaluation: SkeletonResource.AnimationEvaluation = .init()) throws
```

## Discussion

> **Throws**: If the joint hierarchy contains invalid data, or if the underlying resource cannot be created.

## Parameters

- `name`: A unique identifier for the skeleton, used by the animation runtime to link animation clips and retargeting configurations to this skeleton.
- `rootJoint`: The root joint of the skeleton hierarchy.
- `animationEvaluation`: Additional animation-related skeletal data to bake into the resource. Defaults to empty.

## See Also

### Creating a skeleton resource
- [convenience init(from: MeshResource.Skeleton) throws](./init%28from%29.md)
  Creates a skeleton resource from a mesh resource skeleton.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/skeletonresource/init(named:rootjoint:animationevaluation:))*