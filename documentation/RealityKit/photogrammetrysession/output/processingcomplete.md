# PhotogrammetrySession.Output.processingComplete

**Framework**: RealityKit  
**Kind**: case  
**Role**: Case

The session completed a request successfully.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 15.0+
- macOS 12.0+

## Declaration

```swift
case processingComplete
```

## Parameters

- `Request`: The request in progress.
- `Result`: The result of the Object Capture session.

## See Also

### Monitoring session status
- [PhotogrammetrySession.Output.inputComplete](./inputcomplete.md)
  The data ingestion portion of the process is complete.
- [PhotogrammetrySession.Output.processingCancelled](./processingcancelled.md)
  All pending requests are canceled.
- [PhotogrammetrySession.Output.stitchingIncomplete](./stitchingincomplete.md)
  The session reconstruction could not fully stitch all images of the object.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysession/output/processingcomplete)*