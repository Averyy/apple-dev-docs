# PhotogrammetrySession.Output.requestProgressInfo(_:_:)

**Framework**: RealityKit  
**Kind**: case  
**Role**: Case

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 17.0+
- macOS 14.0+

## Declaration

```swift
case requestProgressInfo(PhotogrammetrySession.Request, PhotogrammetrySession.Output.ProgressInfo)
```

## See Also

### Monitoring request status
- [case requestProgress(PhotogrammetrySession.Request, fractionComplete: Double)](./requestprogress%28_,fractioncomplete%29.md)
  A progress update provided by the session.
- [case requestComplete(PhotogrammetrySession.Request, PhotogrammetrySession.Result)](./requestcomplete%28_,_%29.md)
  The session finished handling all pending requests.
- [case requestError(PhotogrammetrySession.Request, any Error)](./requesterror%28_,_%29.md)
  The session aborted a request due to an error.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysession/output/requestprogressinfo(_:_:))*