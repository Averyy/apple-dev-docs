# cameraTracking

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The current state of ARKit camera tracking.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+

## Declaration

```swift
@MainActor
var cameraTracking: ObjectCaptureSession.Tracking { get }
```

## Discussion

The ARKit coaching overylay will be automatically show if this state moves away from `.normal` since the loss of ARKit tracking will cause many of the Object Capture algorithms to pause until the environmental tracking issue is resolved by the user. Also, the app may want to adjust its UI when this state is not `.normal` to allow proper visibility of the coaching overlay.

## See Also

### Configuring a session
- [var feedback: Set<ObjectCaptureSession.Feedback>](./feedback-swift.property.md)
  The current set of active `Feedback` states.
- [ObjectCaptureSession.Feedback](./feedback-swift.enum.md)
  Provides information about possible problems with the capture session.
- [var isPaused: Bool](./ispaused.md)
  A Boolean value that indicates if the capture session is paused.
- [var state: ObjectCaptureSession.CaptureState](./state.md)
  The current state of the capture session.
- [ObjectCaptureSession.Tracking](./tracking.md)
  A data structure that describes the current tracking state for the camera.
- [var configuration: ObjectCaptureSession.Configuration](./configuration-swift.property.md)
  The read-only `Configuration` used to start the capture session.  The configuration can be set by passing it to the `start()` call and it remains immutable after the session is started successfully.
- [ObjectCaptureSession.Configuration](./configuration-swift.struct.md)
  The configuration options for the session which are passed into the `start(imagesDirectory:configuration:)` call.
- [var isAutoCaptureEnabled: Bool](./isautocaptureenabled.md)
  Enables/disables auto-capture system.  If disabled, only manually triggered shots are taken.
- [var shouldPlayHaptics: Bool](./shouldplayhaptics.md)
  Enables/disables haptics on devices that support it.
- [var maximumNumberOfInputImages: Int](./maximumnumberofinputimages.md)
  The maximum number of images that can be used for on-device reconstruction.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/objectcapturesession/cameratracking)*