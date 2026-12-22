# SkeletonResource.JointBuilder

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

A result builder for declaratively constructing the children of a joint.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
@resultBuilder
struct JointBuilder
```

## Overview

Inside the `Joint(_:restPoseTransform:children:)` closure, you can write any mix of:

- **`Joint` literals** — each becomes one child of the parent joint.

  ```swift
  try Joint("root") {
      try Joint("spine")
      try Joint("hip")
  }
  // root.children == [spine, hip]
  ```
- **`[Joint]` values** — each element becomes a child of the parent joint, in array order, alongside any other declarations in the same closure body. Use this when the children are produced from runtime data (e.g. mapped from a flat array) rather than spelled out as literals.

  ```swift
  let kids: [Joint] = ...
  try Joint("root") {
      kids   // every element of kids becomes a child of root
  }
  ```

Both forms can be mixed freely. Each `Joint` in any array can itself be a fully built subtree.

## Topics

### Building joints
- [static func buildBlock([SkeletonResource.Joint]...) -> [SkeletonResource.Joint]](./jointbuilder/buildblock%28_%29.md)
  Combines all joints declared in the closure body into the parent’s `children`.
- [static func buildExpression([SkeletonResource.Joint]) -> [SkeletonResource.Joint]](./jointbuilder/buildexpression%28_%29-10xi7.md)
  Treats a `[Joint]` value in the closure body as a list of children of the parent. All elements become children, in array order; they are siblings of any other joints declared in the same closure body.
- [static func buildExpression(SkeletonResource.Joint) -> [SkeletonResource.Joint]](./jointbuilder/buildexpression%28_%29-14dgc.md)
  Treats a single `Joint` value in the closure body as one child of the parent.
### Type Methods
- [static buildExpression(_:)](./jointbuilder/buildexpression%28_%29.md)
  Treats a single `Joint` value in the closure body as one child of the parent.

## See Also

### Defining the joint hierarchy
- [var rootJoint: SkeletonResource.Joint](./rootjoint.md)
  The root joint of the skeleton hierarchy.
- [SkeletonResource.Joint](./joint.md)
  Describes a single joint of a `Skeleton`


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/skeletonresource/jointbuilder)*