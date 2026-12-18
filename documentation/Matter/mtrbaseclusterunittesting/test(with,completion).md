# test(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Reinitializes attribute storage to its default values.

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
func test(with params: MTRUnitTestingClusterTestParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func test(with params: MTRUnitTestingClusterTestParams?) async throws
```

```objc
- (void) testWithParams:(MTRUnitTestingClusterTestParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command aids unit testing.

## Parameters

- `params`: The parameters of the command, as an [`MTRUnitTestingClusterTestParams`](../mtrunittestingclustertestparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterunittesting/test(with:completion:))*