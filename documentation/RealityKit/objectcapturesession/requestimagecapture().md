# requestImageCapture()

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Requests a manual image capture.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+

## Declaration

```swift
@MainActor
func requestImageCapture()
```

## Discussion

If the session’s state is `.capturing`, call this method to request an image be manually captured at the current location. This function has no effect if the session is in any other state, or if [`canRequestImageCapture`](./canrequestimagecapture.md) is `false`.

## See Also

### Controlling the session
- [func cancel()](./cancel%28%29.md)
  Requests that the capture session be canceled.
- [func finish()](./finish%28%29.md)
  Requests that the capture session be stopped and all data saved.
- [func pause()](./pause%28%29.md)
  Pauses the automatic capture and other resource-intense algorithms.
- [func resume()](./resume%28%29.md)
  Resumes object tracking algorithms after [`pause()`](./pause%28%29.md) is called.
- [func startCapturing()](./startcapturing%28%29.md)
  Begins taking images for object capture.
- [func start(imagesDirectory: URL, configuration: ObjectCaptureSession.Configuration)](./start%28imagesdirectory,configuration%29.md)
  Starts the session with the provided output image directory and optional checkpoint directory.
- [func startDetecting() -> Bool](./startdetecting%28%29.md)
  Requests that the session should start detecting the object in the center of the camera.
- [func resetDetection() -> Bool](./resetdetection%28%29.md)
  Moves the session state from `.detecting` back to `.ready` to reset the bounding box and prepare to select a new one with a new call to `startDetecting()`.
- [func beginNewScanPass()](./beginnewscanpass%28%29.md)
  Resets the state of the capture dial such that the user will need to perform another complete scan pass to fill it and generate a new event in the published property [`userCompletedScanPass`](./usercompletedscanpass.md).
- [func beginNewScanPassAfterFlip()](./beginnewscanpassafterflip%28%29.md)
  Starts the capturing of a new side of the object, to be called after the object is scanned one side and flipped.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/objectcapturesession/requestimagecapture())*