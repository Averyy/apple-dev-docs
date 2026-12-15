# numberOfShotsTaken

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The number of shots taken in the entire capture session so far, including both automatic capture and manual capture.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+

## Declaration

```swift
@MainActor
var numberOfShotsTaken: Int { get }
```

## Discussion

This number includes shots from all scan passes, flipped or unflipped.  It can be directly compared to the `maximumNumberOfInputImages` to keep track of the memory limits required for reconstruction of this session on-device and whether over-capture mode limits are reached for a given session.

## See Also

### Monitoring the session
- [ObjectCaptureSession.CaptureState](./capturestate.md)
  State of the capture session.
- [ObjectCaptureSession.Error](./error.md)
  Errors associated with the top-level computation of this class.
- [var canRequestImageCapture: Bool](./canrequestimagecapture.md)
  Will be `true` only when a call to [`requestImageCapture()`](./requestimagecapture%28%29.md) is expected to be successful. It will be `false` when not in the `.capturing` state or if the session is too busy to currently process a new request. There is a period of time after requesting an image capture where this property will be `false` and a new call to [`requestImageCapture()`](./requestimagecapture%28%29.md)  will not produce a new image.
- [var userCompletedScanPass: Bool](./usercompletedscanpass.md)
  This property starts out `false` at the start of a capture and will switch to `true` when the user has moved the device in a full circular scan pass around the bounding box of the target object and captured enough data to fill completely the capture dial.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/objectcapturesession/numberofshotstaken)*