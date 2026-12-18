# testNullableOptionalRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Tests a nullable, optional argument and reports whether it is present and whether it is null.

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
func testNullableOptionalRequest(with params: MTRUnitTestingClusterTestNullableOptionalRequestParams?, completion: @escaping @Sendable (MTRUnitTestingClusterTestNullableOptionalResponseParams?, (any Error)?) -> Void)
```

```swift
func testNullableOptionalRequest(with params: MTRUnitTestingClusterTestNullableOptionalRequestParams?) async throws -> MTRUnitTestingClusterTestNullableOptionalResponseParams
```

```objc
- (void) testNullableOptionalRequestWithParams:(MTRUnitTestingClusterTestNullableOptionalRequestParams *) params completion:(void (^)(MTRUnitTestingClusterTestNullableOptionalResponseParams *data, NSError *error)) completion;
```

## Discussion

The command takes an argument that is nullable and optional. The response returns a Boolean that indicates whether the argument is present. If the argument is present, the response also returns a Boolean that indicates whether the argument is null. If the argument isn’t null, the response also returns the argument that the command received.

## Parameters

- `params`: The parameters of the command, as an [`MTRUnitTestingClusterTestNullableOptionalRequestParams`](../mtrunittestingclustertestnullableoptionalrequestparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRUnitTestingClusterTestNullableOptionalResponseParams`](../mtrunittestingclustertestnullableoptionalresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterunittesting/testnullableoptionalrequest(with:completion:))*