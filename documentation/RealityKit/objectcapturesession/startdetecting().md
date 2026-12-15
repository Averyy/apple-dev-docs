# startDetecting()

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Requests that the session should start detecting the object in the center of the camera.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+

## Declaration

```swift
@MainActor
func startDetecting() -> Bool
```

## Discussion

If success, the session state eventually transitions to [`ObjectCaptureSession.CaptureState.detecting`](./capturestate/detecting.md) and switches to the bounding box selection mode UI.

This method needs be called in `.ready` state or the call will return false and the state will not change. If there is no horizontal plane detected along the ray originating at the center of the screen it will also return false immediately and remain in `.ready`.

## See Also

### Controlling the session
- [func cancel()](./cancel%28%29.md)
  Requests that the capture session be canceled.
- [func finish()](./finish%28%29.md)
  Requests that the capture session be stopped and all data saved.
- [func pause()](./pause%28%29.md)
  Pauses the automatic capture and other resource-intense algorithms.
- [func requestImageCapture()](./requestimagecapture%28%29.md)
  Requests a manual image capture.
- [func resume()](./resume%28%29.md)
  Resumes object tracking algorithms after [`pause()`](./pause%28%29.md) is called.
- [func startCapturing()](./startcapturing%28%29.md)
  Begins taking images for object capture.
- [func start(imagesDirectory: URL, configuration: ObjectCaptureSession.Configuration)](./start%28imagesdirectory,configuration%29.md)
  Starts the session with the provided output image directory and optional checkpoint directory.
- [func resetDetection() -> Bool](./resetdetection%28%29.md)
  Moves the session state from `.detecting` back to `.ready` to reset the bounding box and prepare to select a new one with a new call to `startDetecting()`.
- [func beginNewScanPass()](./beginnewscanpass%28%29.md)
  Resets the state of the capture dial such that the user will need to perform another complete scan pass to fill it and generate a new event in the published property [`userCompletedScanPass`](./usercompletedscanpass.md).
- [func beginNewScanPassAfterFlip()](./beginnewscanpassafterflip%28%29.md)
  Starts the capturing of a new side of the object, to be called after the object is scanned one side and flipped.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/objectcapturesession/startdetecting())*