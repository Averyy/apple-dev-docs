# isProcessing

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The session is actively processing requests.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 15.0+
- macOS 12.0+

## Declaration

```swift
var isProcessing: Bool { get }
```

## See Also

### Monitoring the session
- [var activeRequests: [PhotogrammetrySession.Request]](./activerequests.md)
  The session’s active request objects.
- [var outputs: PhotogrammetrySession.Outputs](./outputs-swift.property.md)
  Returns the outputs message stream which can be asynchronously iterated on.
- [PhotogrammetrySession.Outputs](./outputs-swift.struct.md)
  An asynchronous sequence of session-related updates.
- [PhotogrammetrySession.Output](./output.md)
  Status updates on the object-creation process.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysession/isprocessing)*