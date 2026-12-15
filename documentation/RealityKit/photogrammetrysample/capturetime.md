# captureTime

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The capture time of the sample.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+

## Declaration

```swift
var captureTime: Date? { get }
```

## See Also

### Identifying the sample
- [let id: Int](./id.md)
  Unique identifier for the sample.  This `id` *must* be in the domain [0, 2147483647].
- [var sessionID: UUID?](./sessionid.md)
  If captured with `ObjectCaptureSession`, this will contain a UUID associated with the session. Note that any `boundingBox` or camera pose information will only be in a consistent coordinate system if the `sessionID` for those samples is the same.  In this sense, the `sessionID` is a tag that defines the coordinate system of all poses and transforms when comparing samples from multiple captures.
- [var scanPassID: Int?](./scanpassid.md)
  If captured with `ObjectCaptureSession`, this will contain the ID of the scan pass within the given `sessionID` in which this sample was captured.  Each new scan pass within a specific `sessionID` will have a different `scanPassID` which can be used to differentiate any associated `boundingBox` data since a new bounding box may have been created after flipping an object and starting a new pass. Note that `scanPassID` can only be equated if the `sessionID` is the same – if the `sessionID` of two samples is different but the `scanPassID` is the same, these are semantically different coordinate systems and data between them is not commensurate. Note that for samples not captured with `ObjectCaptureSession` (where `sessionID` is `nil`), this `scanPassID` is also `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysample/capturetime)*