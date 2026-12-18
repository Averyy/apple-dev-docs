# recordProgram(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Records a specific program or series when it goes live.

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
func recordProgram(with params: MTRChannelClusterRecordProgramParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func recordProgram(with params: MTRChannelClusterRecordProgramParams) async throws
```

```objc
- (void) recordProgramWithParams:(MTRChannelClusterRecordProgramParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

This functionality enables digital video recorder (DVR) recording features.

## Parameters

- `params`: The parameters of the command, as an [`MTRChannelClusterRecordProgramParams`](../mtrchannelclusterrecordprogramparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterchannel/recordprogram(with:completion:))*