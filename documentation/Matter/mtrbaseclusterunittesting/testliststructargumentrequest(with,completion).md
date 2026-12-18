# testListStructArgumentRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Tests a list of structures and reports whether every entry’s b property is true.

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
func testListStructArgumentRequest(with params: MTRUnitTestingClusterTestListStructArgumentRequestParams, completion: @escaping @Sendable (MTRUnitTestingClusterBooleanResponseParams?, (any Error)?) -> Void)
```

```swift
func testListStructArgumentRequest(with params: MTRUnitTestingClusterTestListStructArgumentRequestParams) async throws -> MTRUnitTestingClusterBooleanResponseParams
```

```objc
- (void) testListStructArgumentRequestWithParams:(MTRUnitTestingClusterTestListStructArgumentRequestParams *) params completion:(void (^)(MTRUnitTestingClusterBooleanResponseParams *data, NSError *error)) completion;
```

## Discussion

The command takes an argument that is a list of structures. The response returns `false` if any structure in the list has a `b` property that is `false`; otherwise, `true`, including if the list is empty.

## Parameters

- `params`: The parameters of the command, as an [`MTRUnitTestingClusterTestListStructArgumentRequestParams`](../mtrunittestingclustertestliststructargumentrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRUnitTestingClusterBooleanResponseParams`](../mtrunittestingclusterbooleanresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterunittesting/testliststructargumentrequest(with:completion:))*