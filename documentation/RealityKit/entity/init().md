# init()

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a new entity.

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
@preconcurrency required init()
```

## See Also

### Creating an entity
- [convenience init(components: [any Component])](./init%28components%29-1lmhe.md)
  Creates an entity with multiple components.
- [convenience init<each T>(components: repeat each T)](./init%28components%29-5cxxk.md)
  Creates an entity with one or multiple components.
- [func clone(recursive: Bool) -> Self](./clone%28recursive%29.md)
  Duplicates an entity to create a new entity.
- [func didClone(from: Entity)](./didclone%28from%29.md)
  Tells a newly cloned entity that cloning is complete.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/entity/init())*