# anchors

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The collection of anchors contained in the scene.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 26.0+

## Declaration

```swift
@MainActor
@preconcurrency var anchors: Scene.AnchorCollection { get set }
```

## See Also

### Adding and removing anchors
- [func addAnchor(any HasAnchoring)](./addanchor%28_%29.md)
  Adds an anchor to the scene’s list of anchors.
- [func removeAnchor(any HasAnchoring)](./removeanchor%28_%29.md)
  Removes the specified anchor from the scene.
- [struct AnchorCollection](./anchorcollection.md)
  A collection of anchor entities.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/scene/anchors)*