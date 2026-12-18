# testEmitTestFabricScopedEventRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Logs a fabric-scoped test event to the buffer and returns its event ID.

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
func testEmitTestFabricScopedEventRequest(with params: MTRUnitTestingClusterTestEmitTestFabricScopedEventRequestParams, completion: @escaping @Sendable (MTRUnitTestingClusterTestEmitTestFabricScopedEventResponseParams?, (any Error)?) -> Void)
```

```swift
func testEmitTestFabricScopedEventRequest(with params: MTRUnitTestingClusterTestEmitTestFabricScopedEventRequestParams) async throws -> MTRUnitTestingClusterTestEmitTestFabricScopedEventResponseParams
```

```objc
- (void) testEmitTestFabricScopedEventRequestWithParams:(MTRUnitTestingClusterTestEmitTestFabricScopedEventRequestParams *) params completion:(void (^)(MTRUnitTestingClusterTestEmitTestFabricScopedEventResponseParams *data, NSError *error)) completion;
```

## Discussion

The command takes arguments identical to the properties of `TestFabricScopedEvent` and logs the `TestFabricScopedEvent` to the buffer. It returns an event ID as the response.

## Parameters

- `params`: The parameters of the command, as an [`MTRUnitTestingClusterTestEmitTestFabricScopedEventRequestParams`](../mtrunittestingclustertestemittestfabricscopedeventrequestparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRUnitTestingClusterTestEmitTestFabricScopedEventResponseParams`](../mtrunittestingclustertestemittestfabricscopedeventresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterunittesting/testemittestfabricscopedeventrequest(with:completion:))*