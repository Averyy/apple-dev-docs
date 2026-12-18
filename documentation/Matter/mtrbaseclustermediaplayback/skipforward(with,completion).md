# skipForward(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Skips forward in the media.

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
func skipForward(with params: MTRMediaPlaybackClusterSkipForwardParams, completion: @escaping @Sendable (MTRMediaPlaybackClusterPlaybackResponseParams?, (any Error)?) -> Void)
```

```swift
func skipForward(with params: MTRMediaPlaybackClusterSkipForwardParams) async throws -> MTRMediaPlaybackClusterPlaybackResponseParams
```

```objc
- (void) skipForwardWithParams:(MTRMediaPlaybackClusterSkipForwardParams *) params completion:(void (^)(MTRMediaPlaybackClusterPlaybackResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: An [`MTRMediaPlaybackClusterSkipForwardParams`](../mtrmediaplaybackclusterskipforwardparams.md) object that contains the command’s parameters, including the amount of time to skip forward.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRMediaPlaybackClusterPlaybackResponseParams`](../mtrmediaplaybackclusterplaybackresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustermediaplayback/skipforward(with:completion:))*