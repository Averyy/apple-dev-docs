# play(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Starts playback of the media.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
func play(with params: MTRMediaPlaybackClusterPlayParams?, completion: @escaping @Sendable (MTRMediaPlaybackClusterPlaybackResponseParams?, (any Error)?) -> Void)
```

```swift
func play(with params: MTRMediaPlaybackClusterPlayParams?) async throws -> MTRMediaPlaybackClusterPlaybackResponseParams
```

```objc
- (void) playWithParams:(MTRMediaPlaybackClusterPlayParams *) params completion:(void (^)(MTRMediaPlaybackClusterPlaybackResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRMediaPlaybackClusterPlayParams`](../mtrmediaplaybackclusterplayparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRMediaPlaybackClusterPlaybackResponseParams`](../mtrmediaplaybackclusterplaybackresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustermediaplayback/play(with:completion:))*