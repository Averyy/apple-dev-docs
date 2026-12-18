# testNotHandled(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sends a command that has no arguments and no specific response, and that the server does not handle.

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
func testNotHandled(with params: MTRUnitTestingClusterTestNotHandledParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func testNotHandled(with params: MTRUnitTestingClusterTestNotHandledParams?) async throws
```

```objc
- (void) testNotHandledWithParams:(MTRUnitTestingClusterTestNotHandledParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRUnitTestingClusterTestNotHandledParams`](../mtrunittestingclustertestnothandledparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterunittesting/testnothandled(with:completion:))*