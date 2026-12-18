# testNestedStructListArgumentRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Tests a nested structure list and reports whether every nested structure’s b property is true.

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
func testNestedStructListArgumentRequest(with params: MTRUnitTestingClusterTestNestedStructListArgumentRequestParams, completion: @escaping @Sendable (MTRUnitTestingClusterBooleanResponseParams?, (any Error)?) -> Void)
```

```swift
func testNestedStructListArgumentRequest(with params: MTRUnitTestingClusterTestNestedStructListArgumentRequestParams) async throws -> MTRUnitTestingClusterBooleanResponseParams
```

```objc
- (void) testNestedStructListArgumentRequestWithParams:(MTRUnitTestingClusterTestNestedStructListArgumentRequestParams *) params completion:(void (^)(MTRUnitTestingClusterBooleanResponseParams *data, NSError *error)) completion;
```

## Discussion

The command takes an argument that is a nested structure list. The response returns `false` if there is some structure in `arg1` (either directly in `arg1.c` or in the `arg1.d` list) whose `b` property is `false`, and `true` otherwise.

## Parameters

- `params`: The parameters of the command, as an [`MTRUnitTestingClusterTestNestedStructListArgumentRequestParams`](../mtrunittestingclustertestnestedstructlistargumentrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRUnitTestingClusterBooleanResponseParams`](../mtrunittestingclusterbooleanresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterunittesting/testnestedstructlistargumentrequest(with:completion:))*