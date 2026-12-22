# didClone(from:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Tells a newly cloned entity that cloning is complete.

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
@preconcurrency func didClone(from source: Entity)
```

## Discussion

This method clones all component data automatically. When you clone an entity that stores custom data that’s not part of a component, override the [`didClone(from:)`](./didclone%28from%29.md) method to copy that data manually after the clone finishes.

## Parameters

- `source`: The entity from which the cloned entity was copied.

## See Also

### Creating an entity
- [init()](./init%28%29.md)
  Creates a new entity.
- [convenience init(components: [any Component])](./init%28components%29-1lmhe.md)
  Creates an entity with multiple components.
- [convenience init<each T>(components: repeat each T)](./init%28components%29-5cxxk.md)
  Creates an entity with one or multiple components.
- [func clone(recursive: Bool) -> Self](./clone%28recursive%29.md)
  Duplicates an entity to create a new entity.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/entity/didclone(from:))*