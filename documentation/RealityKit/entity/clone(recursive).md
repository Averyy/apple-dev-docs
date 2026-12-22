# clone(recursive:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Duplicates an entity to create a new entity.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 26.0+
- visionOS

## Declaration

```swift
@MainActor
@preconcurrency func clone(recursive: Bool) -> Self
```

## Return Value

The duplicate.

## Discussion

All component data is cloned automatically. If you clone an entity that stores custom data that’s not part of a component, override the [`didClone(from:)`](./didclone%28from%29.md) method to copy that data manually.

## Parameters

- `recursive`: A Boolean that you set to `true` to recursively copy all the children of the entity. Otherwise, no descendants are copied.

## See Also

### Creating an entity
- [init()](./init%28%29.md)
  Creates a new entity.
- [convenience init(components: [any Component])](./init%28components%29-1lmhe.md)
  Creates an entity with multiple components.
- [convenience init<each T>(components: repeat each T)](./init%28components%29-5cxxk.md)
  Creates an entity with one or multiple components.
- [func didClone(from: Entity)](./didclone%28from%29.md)
  Tells a newly cloned entity that cloning is complete.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/entity/clone(recursive:))*