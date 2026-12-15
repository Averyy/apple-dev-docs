# beginNewScanPassAfterFlip()

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Starts the capturing of a new side of the object, to be called after the object is scanned one side and flipped.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+

## Declaration

```swift
@MainActor
func beginNewScanPassAfterFlip()
```

## Discussion

After capturing one side of an object, the session can be paused and the user can be prompted to flip the object to a new side (e.g. the bottom showing) and then [`beginNewScanPassAfterFlip()`](./beginnewscanpassafterflip%28%29.md) called.   This will transition the session back to the `.ready` state waiting for a new bounding box selection phase to ensure the correct object is captured.   Since the object has been flipped, the miniview capture display in the `ObjectCaptureView`will begin empty after this call.

All captured  images are written to the same output directories and the reconstruction process in [`PhotogrammetrySession`](../photogrammetrysession.md) will stitch these multiple captures together automatically.

Note: [`beginNewScanPassAfterFlip()`](./beginnewscanpassafterflip%28%29.md) should be called *after* the object flipped for best results.

See also [`beginNewScanPass()`](./beginnewscanpass%28%29.md) for the case where the object was not flipped but another capture circle at a different height will be performed on the same side instead.

Calling this function is only valid in object-centric scanning.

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
- [func startDetecting() -> Bool](./startdetecting%28%29.md)
  Requests that the session should start detecting the object in the center of the camera.
- [func resetDetection() -> Bool](./resetdetection%28%29.md)
  Moves the session state from `.detecting` back to `.ready` to reset the bounding box and prepare to select a new one with a new call to `startDetecting()`.
- [func beginNewScanPass()](./beginnewscanpass%28%29.md)
  Resets the state of the capture dial such that the user will need to perform another complete scan pass to fill it and generate a new event in the published property [`userCompletedScanPass`](./usercompletedscanpass.md).


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/objectcapturesession/beginnewscanpassafterflip())*