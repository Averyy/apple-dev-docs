# timedInvokeRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sends a command that responds with a success status when the invocation meets the timed-invoke requirements.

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
func timedInvokeRequest(with params: MTRUnitTestingClusterTimedInvokeRequestParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func timedInvokeRequest(with params: MTRUnitTestingClusterTimedInvokeRequestParams?) async throws
```

```objc
- (void) timedInvokeRequestWithParams:(MTRUnitTestingClusterTimedInvokeRequestParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRUnitTestingClusterTimedInvokeRequestParams`](../mtrunittestingclustertimedinvokerequestparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterunittesting/timedinvokerequest(with:completion:))*