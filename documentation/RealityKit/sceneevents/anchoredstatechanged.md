# SceneEvents.AnchoredStateChanged

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

An event invoked when the anchored state of an anchoring entity changes.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 26.0+
- visionOS

## Declaration

```swift
struct AnchoredStateChanged
```

## Topics

### Characterizing an update
- [let anchor: any HasAnchoring](./anchoredstatechanged/anchor.md)
  The entity whose anchoring state changed.
- [let isAnchored: Bool](./anchoredstatechanged/isanchored.md)
  The current anchoring state of the entity.

## Relationships

### Conforms To
- [Event](../event.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Detecting scene-level updates
- [SceneEvents.Update](./update.md)
  An event invoked once per frame interval that you can use to execute custom logic for each frame.
- [SceneEvents.TrackingStateUpdate](./trackingstateupdate.md)
  An event type that signals a change of device tracking state.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/sceneevents/anchoredstatechanged)*