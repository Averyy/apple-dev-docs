# presentRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Appends a message to the list of messages the device presents.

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
func presentRequest(with params: MTRMessagesClusterPresentMessagesRequestParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func presentRequest(with params: MTRMessagesClusterPresentMessagesRequestParams) async throws
```

```objc
- (void) presentMessagesRequestWithParams:(MTRMessagesClusterPresentMessagesRequestParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The server appends the message in the passed properties to the `Messages` attribute.

## Parameters

- `params`: The parameters of the command, as an [`MTRMessagesClusterPresentMessagesRequestParams`](../mtrmessagesclusterpresentmessagesrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustermessages/presentrequest(with:completion:))*