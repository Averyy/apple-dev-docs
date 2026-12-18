# requestCommissioningApproval(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Requests approval for a future commissioning request.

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
func requestCommissioningApproval(with params: MTRCommissionerControlClusterRequestCommissioningApprovalParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func requestCommissioningApproval(with params: MTRCommissionerControlClusterRequestCommissioningApprovalParams) async throws
```

```objc
- (void) requestCommissioningApprovalWithParams:(MTRCommissionerControlClusterRequestCommissioningApprovalParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

Send this command to request approval for a future call to [`commissionNode(with:completion:)`](./commissionnode%28with,completion%29.md).

## Parameters

- `params`: The parameters of the command, as an [`MTRCommissionerControlClusterRequestCommissioningApprovalParams`](../mtrcommissionercontrolclusterrequestcommissioningapprovalparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustercommissionercontrol/requestcommissioningapproval(with:completion:))*