# buildExpression(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Type Method

Treats a single `Joint` value in the closure body as one child of the parent.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
static func buildExpression(_ expression: SkeletonResource.Joint) -> [SkeletonResource.Joint]
```

**Other overloads**:

```swift
static func buildExpression(_ expression: [SkeletonResource.Joint]) -> [SkeletonResource.Joint]
```

## See Also

### Building joints
- [static func buildBlock([SkeletonResource.Joint]...) -> [SkeletonResource.Joint]](./buildblock%28_%29.md)
  Combines all joints declared in the closure body into the parent’s `children`.
- [static func buildExpression([SkeletonResource.Joint]) -> [SkeletonResource.Joint]](./buildexpression%28_%29-10xi7.md)
  Treats a `[Joint]` value in the closure body as a list of children of the parent. All elements become children, in array order; they are siblings of any other joints declared in the same closure body.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/skeletonresource/jointbuilder/buildexpression(_:)-14dgc)*