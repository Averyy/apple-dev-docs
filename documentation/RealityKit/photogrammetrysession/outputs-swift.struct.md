# PhotogrammetrySession.Outputs

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

An asynchronous sequence of session-related updates.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 15.0+
- macOS 12.0+

## Declaration

```swift
struct Outputs
```

## Topics

### Iterating the collection
- [func makeAsyncIterator() -> PhotogrammetrySession.Outputs.Iterator](./outputs-swift.struct/makeasynciterator%28%29.md)
  Creates an asynchronous iterator for the collection.
### Describing the sequence
- [PhotogrammetrySession.Outputs.Element](./outputs-swift.struct/element.md)
  The type of element used for Photogrammetry Session updates.
- [PhotogrammetrySession.Outputs.Iterator](./outputs-swift.struct/iterator.md)
  An object for iterating over published output objects.

## Relationships

### Conforms To
- [AsyncSequence](../../Swift/asyncsequence.md)

## See Also

### Monitoring the session
- [var activeRequests: [PhotogrammetrySession.Request]](./activerequests.md)
  The session’s active request objects.
- [var isProcessing: Bool](./isprocessing.md)
  The session is actively processing requests.
- [var outputs: PhotogrammetrySession.Outputs](./outputs-swift.property.md)
  Returns the outputs message stream which can be asynchronously iterated on.
- [PhotogrammetrySession.Output](./output.md)
  Status updates on the object-creation process.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysession/outputs-swift.struct)*