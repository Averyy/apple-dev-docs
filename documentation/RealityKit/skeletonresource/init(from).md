# init(from:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a skeleton resource from a mesh resource skeleton.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
convenience init(from skeleton: MeshResource.Skeleton) throws
```

## Discussion

> **Throws**: If the skeleton asset cannot be created.

## Parameters

- `skeleton`: The mesh resource skeleton to convert.

## See Also

### Creating a skeleton resource
- [convenience init(named: String, rootJoint: SkeletonResource.Joint, animationEvaluation: SkeletonResource.AnimationEvaluation) throws](./init%28named,rootjoint,animationevaluation%29.md)
  Creates a skeleton resource with the specified name, joint hierarchy, and animation-evaluation data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/skeletonresource/init(from:))*