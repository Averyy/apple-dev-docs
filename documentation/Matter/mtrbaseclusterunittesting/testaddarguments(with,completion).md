# testAddArguments(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sends two arguments and receives their sum in the response.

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
func testAddArguments(with params: MTRUnitTestingClusterTestAddArgumentsParams, completion: @escaping @Sendable (MTRUnitTestingClusterTestAddArgumentsResponseParams?, (any Error)?) -> Void)
```

```swift
func testAddArguments(with params: MTRUnitTestingClusterTestAddArgumentsParams) async throws -> MTRUnitTestingClusterTestAddArgumentsResponseParams
```

```objc
- (void) testAddArgumentsWithParams:(MTRUnitTestingClusterTestAddArgumentsParams *) params completion:(void (^)(MTRUnitTestingClusterTestAddArgumentsResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRUnitTestingClusterTestAddArgumentsParams`](../mtrunittestingclustertestaddargumentsparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRUnitTestingClusterTestAddArgumentsResponseParams`](../mtrunittestingclustertestaddargumentsresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterunittesting/testaddarguments(with:completion:))*