# testNestedStructArgumentRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sends a command with a nested-structure argument and receives a response that echoes the nested structure’s b property.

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
func testNestedStructArgumentRequest(with params: MTRUnitTestingClusterTestNestedStructArgumentRequestParams, completion: @escaping @Sendable (MTRUnitTestingClusterBooleanResponseParams?, (any Error)?) -> Void)
```

```swift
func testNestedStructArgumentRequest(with params: MTRUnitTestingClusterTestNestedStructArgumentRequestParams) async throws -> MTRUnitTestingClusterBooleanResponseParams
```

```objc
- (void) testNestedStructArgumentRequestWithParams:(MTRUnitTestingClusterTestNestedStructArgumentRequestParams *) params completion:(void (^)(MTRUnitTestingClusterBooleanResponseParams *data, NSError *error)) completion;
```

## Discussion

The response echoes the `b` property of `arg1.c`.

## Parameters

- `params`: The parameters of the command, as an [`MTRUnitTestingClusterTestNestedStructArgumentRequestParams`](../mtrunittestingclustertestnestedstructargumentrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRUnitTestingClusterBooleanResponseParams`](../mtrunittestingclusterbooleanresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterunittesting/testnestedstructargumentrequest(with:completion:))*