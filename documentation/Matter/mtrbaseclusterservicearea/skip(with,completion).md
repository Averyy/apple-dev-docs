# skip(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Skips the given area and attempts to operate in the remaining selected areas.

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
func skip(with params: MTRServiceAreaClusterSkipAreaParams, completion: @escaping @Sendable (MTRServiceAreaClusterSkipAreaResponseParams?, (any Error)?) -> Void)
```

```swift
func skip(with params: MTRServiceAreaClusterSkipAreaParams) async throws -> MTRServiceAreaClusterSkipAreaResponseParams
```

```objc
- (void) skipAreaWithParams:(MTRServiceAreaClusterSkipAreaParams *) params completion:(void (^)(MTRServiceAreaClusterSkipAreaResponseParams *data, NSError *error)) completion;
```

## Discussion

The device attempts to operate in the areas in the `SelectedAreas` attribute list that it has not skipped or completed. When it has skipped or completed all of them, it stops operating.

## Parameters

- `params`: The parameters of the command, as an [`MTRServiceAreaClusterSkipAreaParams`](../mtrserviceareaclusterskipareaparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRServiceAreaClusterSkipAreaResponseParams`](../mtrserviceareaclusterskiparearesponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterservicearea/skip(with:completion:))*