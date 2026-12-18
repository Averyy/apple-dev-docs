# testEnumsRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sends a vendor ID and an enumeration value that the server echoes back.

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
func testEnumsRequest(with params: MTRUnitTestingClusterTestEnumsRequestParams, completion: @escaping @Sendable (MTRUnitTestingClusterTestEnumsResponseParams?, (any Error)?) -> Void)
```

```swift
func testEnumsRequest(with params: MTRUnitTestingClusterTestEnumsRequestParams) async throws -> MTRUnitTestingClusterTestEnumsResponseParams
```

```objc
- (void) testEnumsRequestWithParams:(MTRUnitTestingClusterTestEnumsRequestParams *) params completion:(void (^)(MTRUnitTestingClusterTestEnumsResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRUnitTestingClusterTestEnumsRequestParams`](../mtrunittestingclustertestenumsrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRUnitTestingClusterTestEnumsResponseParams`](../mtrunittestingclustertestenumsresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterunittesting/testenumsrequest(with:completion:))*