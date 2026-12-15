# ObjectCaptureSession.Updates

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

Used to provide an `AsyncSequence` of change events for the observable properties.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+

## Declaration

```swift
struct Updates<Element> where Element : Sendable
```

## Topics

### Structures
- [ObjectCaptureSession.Updates.Iterator](./updates/iterator.md)

## Relationships

### Conforms To
- [AsyncSequence](../../Swift/asyncsequence.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Observing session updates
- [var stateUpdates: ObjectCaptureSession.Updates<ObjectCaptureSession.CaptureState>](./stateupdates.md)
  The `Updates` `AsyncSequence` for the `state` property.
- [var feedbackUpdates: ObjectCaptureSession.Updates<Set<ObjectCaptureSession.Feedback>>](./feedbackupdates.md)
  The `Updates` `AsyncSequence` for the `feedback` property.
- [var cameraTrackingUpdates: ObjectCaptureSession.Updates<ObjectCaptureSession.Tracking>](./cameratrackingupdates.md)
  The `Updates` `AsyncSequence` for the `cameraTracking` property.
- [var isPausedUpdates: ObjectCaptureSession.Updates<Bool>](./ispausedupdates.md)
  The `Updates` `AsyncSequence` for the `isPaused` property.
- [var canRequestImageCaptureUpdates: ObjectCaptureSession.Updates<Bool>](./canrequestimagecaptureupdates.md)
  The `Updates` `AsyncSequence` for the `canRequestImagecapture` property.
- [var numberOfShotsTakenUpdates: ObjectCaptureSession.Updates<Int>](./numberofshotstakenupdates.md)
  The `Updates` `AsyncSequence` for the `numberOfShotsTaken` property.
- [var userCompletedScanPassUpdates: ObjectCaptureSession.Updates<Bool>](./usercompletedscanpassupdates.md)
  The `Updates` `AsyncSequence` for the `userCompletedScanPass` property.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/objectcapturesession/updates)*