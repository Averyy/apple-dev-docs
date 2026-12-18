# navigateTarget(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Navigates the user interface to the identified target.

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
func navigateTarget(with params: MTRTargetNavigatorClusterNavigateTargetParams, completion: @escaping @Sendable (MTRTargetNavigatorClusterNavigateTargetResponseParams?, (any Error)?) -> Void)
```

```swift
func navigateTarget(with params: MTRTargetNavigatorClusterNavigateTargetParams) async throws -> MTRTargetNavigatorClusterNavigateTargetResponseParams
```

```objc
- (void) navigateTargetWithParams:(MTRTargetNavigatorClusterNavigateTargetParams *) params completion:(void (^)(MTRTargetNavigatorClusterNavigateTargetResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRTargetNavigatorClusterNavigateTargetParams`](../mtrtargetnavigatorclusternavigatetargetparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRTargetNavigatorClusterNavigateTargetResponseParams`](../mtrtargetnavigatorclusternavigatetargetresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustertargetnavigator/navigatetarget(with:completion:))*