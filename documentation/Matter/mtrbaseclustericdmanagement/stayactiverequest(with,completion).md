# stayActiveRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Requests that the server stay in active mode for at least a given duration.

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
func stayActiveRequest(with params: MTRICDManagementClusterStayActiveRequestParams, completion: @escaping @Sendable (MTRICDManagementClusterStayActiveResponseParams?, (any Error)?) -> Void)
```

```swift
func stayActiveRequest(with params: MTRICDManagementClusterStayActiveRequestParams) async throws -> MTRICDManagementClusterStayActiveResponseParams
```

```objc
- (void) stayActiveRequestWithParams:(MTRICDManagementClusterStayActiveRequestParams *) params completion:(void (^)(MTRICDManagementClusterStayActiveResponseParams *data, NSError *error)) completion;
```

## Discussion

The duration is in milliseconds, measured from when the server receives the command.

## Parameters

- `params`: The parameters of the command, as an [`MTRICDManagementClusterStayActiveRequestParams`](../mtricdmanagementclusterstayactiverequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRICDManagementClusterStayActiveResponseParams`](../mtricdmanagementclusterstayactiveresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustericdmanagement/stayactiverequest(with:completion:))*