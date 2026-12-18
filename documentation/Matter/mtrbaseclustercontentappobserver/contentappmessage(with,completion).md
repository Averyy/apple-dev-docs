# contentAppMessage(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sends a message that the content app can parse and interpret.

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
func contentAppMessage(with params: MTRContentAppObserverClusterContentAppMessageParams, completion: @escaping @Sendable (MTRContentAppObserverClusterContentAppMessageResponseParams?, (any Error)?) -> Void)
```

```swift
func contentAppMessage(with params: MTRContentAppObserverClusterContentAppMessageParams) async throws -> MTRContentAppObserverClusterContentAppMessageResponseParams
```

```objc
- (void) contentAppMessageWithParams:(MTRContentAppObserverClusterContentAppMessageParams *) params completion:(void (^)(MTRContentAppObserverClusterContentAppMessageResponseParams *data, NSError *error)) completion;
```

## Discussion

The receiving app can parse and interpret the data field.

## Parameters

- `params`: The parameters of the command, as an [`MTRContentAppObserverClusterContentAppMessageParams`](../mtrcontentappobserverclustercontentappmessageparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRContentAppObserverClusterContentAppMessageResponseParams`](../mtrcontentappobserverclustercontentappmessageresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustercontentappobserver/contentappmessage(with:completion:))*