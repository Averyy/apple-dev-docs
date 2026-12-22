# init(named:rootJoint:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates an IK rig from a joint hierarchy.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(named name: String, rootJoint: SkeletonResource.Joint) throws
```

## Discussion

> **Throws**: If the joint hierarchy contains invalid data.

## Parameters

- `name`: The name to associate with the rig.
- `rootJoint`: The root joint of the skeleton hierarchy to derive the rig from.

## See Also

### Creating a rig
- [init(for: MeshResource.Skeleton) throws](./init%28for%29.md)
  Creates an inverse kinematics rig definition for the provided skeleton.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/ikrig/init(named:rootjoint:))*