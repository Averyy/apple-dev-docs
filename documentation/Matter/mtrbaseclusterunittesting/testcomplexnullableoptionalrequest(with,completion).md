# testComplexNullableOptionalRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Tests how the server handles nullable and optional command arguments.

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
func testComplexNullableOptionalRequest(with params: MTRUnitTestingClusterTestComplexNullableOptionalRequestParams, completion: @escaping @Sendable (MTRUnitTestingClusterTestComplexNullableOptionalResponseParams?, (any Error)?) -> Void)
```

```swift
func testComplexNullableOptionalRequest(with params: MTRUnitTestingClusterTestComplexNullableOptionalRequestParams) async throws -> MTRUnitTestingClusterTestComplexNullableOptionalResponseParams
```

```objc
- (void) testComplexNullableOptionalRequestWithParams:(MTRUnitTestingClusterTestComplexNullableOptionalRequestParams *) params completion:(void (^)(MTRUnitTestingClusterTestComplexNullableOptionalResponseParams *data, NSError *error)) completion;
```

## Discussion

The command takes various arguments that can be nullable, optional, or both. The response reports which arguments the command received and the state of each.

## Parameters

- `params`: The parameters of the command, as an [`MTRUnitTestingClusterTestComplexNullableOptionalRequestParams`](../mtrunittestingclustertestcomplexnullableoptionalrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRUnitTestingClusterTestComplexNullableOptionalResponseParams`](../mtrunittestingclustertestcomplexnullableoptionalresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterunittesting/testcomplexnullableoptionalrequest(with:completion:))*