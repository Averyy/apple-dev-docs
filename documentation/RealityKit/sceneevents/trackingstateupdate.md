# SceneEvents.TrackingStateUpdate

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

An event type that signals a change of device tracking state.

**Availability**:
- visionOS 26.0+

## Declaration

```swift
struct TrackingStateUpdate
```

## Topics

### Instance Properties
- [let current: SceneEvents.TrackingStateUpdate.State](./trackingstateupdate/current.md)
  The current tracking state of the device.
- [let previous: SceneEvents.TrackingStateUpdate.State](./trackingstateupdate/previous.md)
  The previous tracking state of the device.
### Enumerations
- [SceneEvents.TrackingStateUpdate.State](./trackingstateupdate/state.md)
  Constants that specify the current tracking status.

## Relationships

### Conforms To
- [Event](../event.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Detecting scene-level updates
- [SceneEvents.Update](./update.md)
  An event invoked once per frame interval that you can use to execute custom logic for each frame.
- [SceneEvents.AnchoredStateChanged](./anchoredstatechanged.md)
  An event invoked when the anchored state of an anchoring entity changes.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/sceneevents/trackingstateupdate)*