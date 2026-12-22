# gestureRecognizer(_:shouldReceive:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 14.0+

## Declaration

```swift
@MainActor
@preconcurrency @objc dynamic func gestureRecognizer(_ gestureRecognizer: UIGestureRecognizer, shouldReceive touch: UITouch) -> Bool
```

## See Also

### Adding gesture recognizers to entities
- [func installGestures(ARView.EntityGestures, for: any HasCollision) -> [any EntityGestureRecognizer]](./installgestures%28_,for%29.md)
  Installs standard gestures onto the given entity, configured to be recognized simultaneously.
- [func gestureRecognizer(UIGestureRecognizer, shouldRecognizeSimultaneouslyWith: UIGestureRecognizer) -> Bool](./gesturerecognizer%28_,shouldrecognizesimultaneouslywith%29.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/arview/gesturerecognizer(_:shouldreceive:))*