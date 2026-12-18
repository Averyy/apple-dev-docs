# setActiveDatasetRequestWith(_:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the active dataset of the border router’s Thread network.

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
func setActiveDatasetRequestWith(_ params: MTRThreadBorderRouterManagementClusterSetActiveDatasetRequestParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func setActiveDatasetRequestWith(_ params: MTRThreadBorderRouterManagementClusterSetActiveDatasetRequestParams) async throws
```

```objc
- (void) setActiveDatasetRequestWithParams:(MTRThreadBorderRouterManagementClusterSetActiveDatasetRequestParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command works only when the border router’s `ActiveDatasetTimestamp` attribute is `null`; otherwise, the command fails with an invalid-in-state status. Start the fail-safe timer before you invoke this command.

## Parameters

- `params`: The parameters of the command, as an [`MTRThreadBorderRouterManagementClusterSetActiveDatasetRequestParams`](../mtrthreadborderroutermanagementclustersetactivedatasetrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterthreadborderroutermanagement/setactivedatasetrequestwith(_:completion:))*