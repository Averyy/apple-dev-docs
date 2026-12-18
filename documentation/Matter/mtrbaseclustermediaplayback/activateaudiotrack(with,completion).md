# activateAudioTrack(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Activates a specific audio track for the media that is playing.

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
func activateAudioTrack(with params: MTRMediaPlaybackClusterActivateAudioTrackParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func activateAudioTrack(with params: MTRMediaPlaybackClusterActivateAudioTrackParams) async throws
```

```objc
- (void) activateAudioTrackWithParams:(MTRMediaPlaybackClusterActivateAudioTrackParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: An [`MTRMediaPlaybackClusterActivateAudioTrackParams`](../mtrmediaplaybackclusteractivateaudiotrackparams.md) object that contains the command’s parameters, including the audio track to activate.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustermediaplayback/activateaudiotrack(with:completion:))*