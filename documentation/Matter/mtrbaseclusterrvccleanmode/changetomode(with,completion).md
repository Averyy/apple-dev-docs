# changeToMode(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Changes device modes.

**Availability**:
- iOS 17.4+
- iPadOS 17.4+
- Mac Catalyst 17.4+
- macOS 14.4+
- tvOS 17.4+
- visionOS 1.1+
- watchOS 10.4+

## Declaration

```swift
func changeToMode(with params: MTRRVCCleanModeClusterChangeToModeParams, completion: @escaping @Sendable (MTRRVCCleanModeClusterChangeToModeResponseParams?, (any Error)?) -> Void)
```

```swift
func changeToMode(with params: MTRRVCCleanModeClusterChangeToModeParams) async throws -> MTRRVCCleanModeClusterChangeToModeResponseParams
```

```objc
- (void) changeToModeWithParams:(MTRRVCCleanModeClusterChangeToModeParams *) params completion:(void (^)(MTRRVCCleanModeClusterChangeToModeResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRRVCCleanModeClusterChangeToModeParams`](../mtrrvccleanmodeclusterchangetomodeparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRRVCCleanModeClusterChangeToModeResponseParams`](../mtrrvccleanmodeclusterchangetomoderesponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterrvccleanmode/changetomode(with:completion:))*