# testSpecific(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sends a command that has no arguments and receives a specific response.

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
func testSpecific(with params: MTRUnitTestingClusterTestSpecificParams?, completion: @escaping @Sendable (MTRUnitTestingClusterTestSpecificResponseParams?, (any Error)?) -> Void)
```

```swift
func testSpecific(with params: MTRUnitTestingClusterTestSpecificParams?) async throws -> MTRUnitTestingClusterTestSpecificResponseParams
```

```objc
- (void) testSpecificWithParams:(MTRUnitTestingClusterTestSpecificParams *) params completion:(void (^)(MTRUnitTestingClusterTestSpecificResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRUnitTestingClusterTestSpecificParams`](../mtrunittestingclustertestspecificparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRUnitTestingClusterTestSpecificResponseParams`](../mtrunittestingclustertestspecificresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterunittesting/testspecific(with:completion:))*