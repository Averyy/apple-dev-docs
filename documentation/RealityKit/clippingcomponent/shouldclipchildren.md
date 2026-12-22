# shouldClipChildren

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

Controls whether child entities are clipped by this component’s bounds.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var shouldClipChildren: Bool
```

## Discussion

When `true`, all descendant entities in the hierarchy will be clipped to this entity’s clipping bounds.

When `false`, only the entity with this component is affected (if `shouldClipSelf` is `true`).

## See Also

### Configuring clipping behavior
- [var shouldClipSelf: Bool](./shouldclipself.md)
  Controls whether the entity itself is clipped by this component’s bounds.
- [var bounds: BoundingBox](./bounds.md)
  The bounding box that defines the clipping region in the entity’s local coordinate space.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clippingcomponent/shouldclipchildren)*