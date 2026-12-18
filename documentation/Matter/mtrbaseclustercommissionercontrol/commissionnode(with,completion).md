# commissionNode(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Requests that the server begin commissioning a previously approved request.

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
func commissionNode(with params: MTRCommissionerControlClusterCommissionNodeParams, completion: @escaping @Sendable (MTRCommissionerControlClusterReverseOpenCommissioningWindowParams?, (any Error)?) -> Void)
```

```swift
func commissionNode(with params: MTRCommissionerControlClusterCommissionNodeParams) async throws -> MTRCommissionerControlClusterReverseOpenCommissioningWindowParams
```

```objc
- (void) commissionNodeWithParams:(MTRCommissionerControlClusterCommissionNodeParams *) params completion:(void (^)(MTRCommissionerControlClusterReverseOpenCommissioningWindowParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRCommissionerControlClusterCommissionNodeParams`](../mtrcommissionercontrolclustercommissionnodeparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRCommissionerControlClusterReverseOpenCommissioningWindowParams`](../mtrcommissionercontrolclusterreverseopencommissioningwindowparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustercommissionercontrol/commissionnode(with:completion:))*