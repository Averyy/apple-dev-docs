# ObjectCaptureSession.Configuration

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

The configuration options for the session which are passed into the `start(imagesDirectory:configuration:)` call.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+

## Declaration

```swift
struct Configuration
```

## Topics

### Initializers
- [init()](./configuration-swift.struct/init%28%29.md)
### Instance Properties
- [var checkpointDirectory: URL?](./configuration-swift.struct/checkpointdirectory.md)
  An optional directory to store data about session progress which may be used to speed up on-device reconstruction by passing into the `PhotogrammetrySession.Configuration`. If you provide a value for `checkpointDirectory`, it also needs to point to an empty, writable directory. If the directory is not writable or already contains data, the session moves to the `.failed(Error)` state.
- [var isOverCaptureEnabled: Bool](./configuration-swift.struct/isovercaptureenabled.md)
  Enables the session to continue capturing even after the number of captured images exceeds `maximumNumberOfInputImages`.  This setting is meant for use when the images are intended to be transferred to macOS for model reconstruction.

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
- [var cameraTracking: ObjectCaptureSession.Tracking](./cameratracking.md)
  The current state of ARKit camera tracking.
- [ObjectCaptureSession.Tracking](./tracking.md)
  A data structure that describes the current tracking state for the camera.
- [var configuration: ObjectCaptureSession.Configuration](./configuration-swift.property.md)
  The read-only `Configuration` used to start the capture session.  The configuration can be set by passing it to the `start()` call and it remains immutable after the session is started successfully.
- [var isAutoCaptureEnabled: Bool](./isautocaptureenabled.md)
  Enables/disables auto-capture system.  If disabled, only manually triggered shots are taken.
- [var shouldPlayHaptics: Bool](./shouldplayhaptics.md)
  Enables/disables haptics on devices that support it.
- [var maximumNumberOfInputImages: Int](./maximumnumberofinputimages.md)
  The maximum number of images that can be used for on-device reconstruction.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/objectcapturesession/configuration-swift.struct)*