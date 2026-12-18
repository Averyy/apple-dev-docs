# deactivateTextTrack(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Deactivates the active text track for the media that is playing.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+
- macOS 15.4+
- tvOS 18.4+
- visionOS 2.4+
- watchOS 11.4+

## Declaration

```swift
func deactivateTextTrack(with params: MTRMediaPlaybackClusterDeactivateTextTrackParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func deactivateTextTrack(with params: MTRMediaPlaybackClusterDeactivateTextTrackParams?) async throws
```

```objc
- (void) deactivateTextTrackWithParams:(MTRMediaPlaybackClusterDeactivateTextTrackParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRMediaPlaybackClusterDeactivateTextTrackParams`](../mtrmediaplaybackclusterdeactivatetexttrackparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustermediaplayback/deactivatetexttrack(with:completion:))*