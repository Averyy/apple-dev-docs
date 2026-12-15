# PhotogrammetrySession.Output.stitchingIncomplete

**Framework**: RealityKit  
**Kind**: case  
**Role**: Case

The session reconstruction could not fully stitch all images of the object.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 17.0+
- macOS 14.0+

## Declaration

```swift
case stitchingIncomplete
```

## Discussion

This may indicate that sections of the reconstructed model (such as the bottom after a flip) are incomplete. This may occur if a non-rigid object is flipped such that its shape subtly changes before and after the flip or if an object is shiny and lighting causes highlight changes across a flip.  It is recommended that users are reminded of proper object and environment selection if this message is output, and that they check their model for potential issues.

## See Also

### Monitoring session status
- [PhotogrammetrySession.Output.inputComplete](./inputcomplete.md)
  The data ingestion portion of the process is complete.
- [PhotogrammetrySession.Output.processingComplete](./processingcomplete.md)
  The session completed a request successfully.
- [PhotogrammetrySession.Output.processingCancelled](./processingcancelled.md)
  All pending requests are canceled.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysession/output/stitchingincomplete)*