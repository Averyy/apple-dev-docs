# userCompletedScanPass

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

This property starts out `false` at the start of a capture and will switch to `true` when the user has moved the device in a full circular scan pass around the bounding box of the target object and captured enough data to fill completely the capture dial.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+

## Declaration

```swift
@MainActor
var userCompletedScanPass: Bool { get }
```

## Discussion

It is reset to `false` in a given capture session whenever either:

1. [`beginNewScanPassAfterFlip()`](./beginnewscanpassafterflip%28%29.md) is called to start a new scan pass for a flipped object. or
2. [`beginNewScanPass()`](./beginnewscanpass%28%29.md) is called to start a new scan pass on an unflipped object.

## See Also

### Monitoring the session
- [ObjectCaptureSession.CaptureState](./capturestate.md)
  State of the capture session.
- [ObjectCaptureSession.Error](./error.md)
  Errors associated with the top-level computation of this class.
- [var canRequestImageCapture: Bool](./canrequestimagecapture.md)
  Will be `true` only when a call to [`requestImageCapture()`](./requestimagecapture%28%29.md) is expected to be successful. It will be `false` when not in the `.capturing` state or if the session is too busy to currently process a new request. There is a period of time after requesting an image capture where this property will be `false` and a new call to [`requestImageCapture()`](./requestimagecapture%28%29.md)  will not produce a new image.
- [var numberOfShotsTaken: Int](./numberofshotstaken.md)
  The number of shots taken in the entire capture session so far, including both automatic capture and manual capture.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/objectcapturesession/usercompletedscanpass)*