# skip(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Changes the channel by a given number of positions, wrapping at the ends of the channel list.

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
func skip(with params: MTRChannelClusterSkipChannelParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func skip(with params: MTRChannelClusterSkipChannelParams) async throws
```

```objc
- (void) skipChannelWithParams:(MTRChannelClusterSkipChannelParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command provides channel up and channel down functionality, and allows channel index jumps of the size that the `Count` field gives. When the increase or decrease is larger than the number of channels remaining in that direction, the channel wraps to the beginning or end of the channel list and continues. For example, if the current channel is at index 0 and the count is -1, the current channel changes to the last channel.

## Parameters

- `params`: The parameters of the command, as an [`MTRChannelClusterSkipChannelParams`](../mtrchannelclusterskipchannelparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterchannel/skip(with:completion:))*