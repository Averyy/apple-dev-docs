# getProgramGuide(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Retrieves the program guide, using the parameters you provide as filters.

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
func getProgramGuide(with params: MTRChannelClusterGetProgramGuideParams?, completion: @escaping @Sendable (MTRChannelClusterProgramGuideResponseParams?, (any Error)?) -> Void)
```

```swift
func programGuide(with params: MTRChannelClusterGetProgramGuideParams?) async throws -> MTRChannelClusterProgramGuideResponseParams
```

```objc
- (void) getProgramGuideWithParams:(MTRChannelClusterGetProgramGuideParams *) params completion:(void (^)(MTRChannelClusterProgramGuideResponseParams *data, NSError *error)) completion;
```

## Discussion

The command accepts several filter parameters to return specific schedule and program information from a content app. The completion handler receives an [`MTRChannelClusterProgramGuideResponseParams`](../mtrchannelclusterprogramguideresponseparams.md) object.

## Parameters

- `params`: The parameters of the command, as an [`MTRChannelClusterGetProgramGuideParams`](../mtrchannelclustergetprogramguideparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRChannelClusterProgramGuideResponseParams`](../mtrchannelclusterprogramguideresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterchannel/getprogramguide(with:completion:))*