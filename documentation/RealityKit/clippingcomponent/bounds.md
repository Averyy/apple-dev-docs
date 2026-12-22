# bounds

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The bounding box that defines the clipping region in the entity’s local coordinate space.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var bounds: BoundingBox
```

## Discussion

Content outside this bounding box will be clipped (hard edge or faded out based on feathering). The bounds are defined relative to the entity’s origin and are affected by the entity’s transform.

## See Also

### Configuring clipping behavior
- [var shouldClipChildren: Bool](./shouldclipchildren.md)
  Controls whether child entities are clipped by this component’s bounds.
- [var shouldClipSelf: Bool](./shouldclipself.md)
  Controls whether the entity itself is clipped by this component’s bounds.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clippingcomponent/bounds)*