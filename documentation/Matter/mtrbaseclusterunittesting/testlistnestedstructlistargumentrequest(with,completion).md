# testListNestedStructListArgumentRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Tests a list of nested structure lists and reports whether every nested structure’s b property is true.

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
func testListNestedStructListArgumentRequest(with params: MTRUnitTestingClusterTestListNestedStructListArgumentRequestParams, completion: @escaping @Sendable (MTRUnitTestingClusterBooleanResponseParams?, (any Error)?) -> Void)
```

```swift
func testListNestedStructListArgumentRequest(with params: MTRUnitTestingClusterTestListNestedStructListArgumentRequestParams) async throws -> MTRUnitTestingClusterBooleanResponseParams
```

```objc
- (void) testListNestedStructListArgumentRequestWithParams:(MTRUnitTestingClusterTestListNestedStructListArgumentRequestParams *) params completion:(void (^)(MTRUnitTestingClusterBooleanResponseParams *data, NSError *error)) completion;
```

## Discussion

The command takes an argument that is a list of nested structure lists. The response returns `false` if there is some structure in `arg1` (either directly as the `c` property of an entry or in the `d` list of an entry) whose `b` property is `false`; otherwise, `true` including if the list is empty.

## Parameters

- `params`: The parameters of the command, as an [`MTRUnitTestingClusterTestListNestedStructListArgumentRequestParams`](../mtrunittestingclustertestlistnestedstructlistargumentrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRUnitTestingClusterBooleanResponseParams`](../mtrunittestingclusterbooleanresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterunittesting/testlistnestedstructlistargumentrequest(with:completion:))*