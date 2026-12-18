# selectAreas(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Selects the set of areas where the device operates.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+
- macOS 15.4+
- tvOS 18.4+
- visionOS 2.4+
- watchOS 11.4+

## Declaration

```swift
func selectAreas(with params: MTRServiceAreaClusterSelectAreasParams, completion: @escaping @Sendable (MTRServiceAreaClusterSelectAreasResponseParams?, (any Error)?) -> Void)
```

```swift
func selectAreas(with params: MTRServiceAreaClusterSelectAreasParams) async throws -> MTRServiceAreaClusterSelectAreasResponseParams
```

```objc
- (void) selectAreasWithParams:(MTRServiceAreaClusterSelectAreasParams *) params completion:(void (^)(MTRServiceAreaClusterSelectAreasResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRServiceAreaClusterSelectAreasParams`](../mtrserviceareaclusterselectareasparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRServiceAreaClusterSelectAreasResponseParams`](../mtrserviceareaclusterselectareasresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterservicearea/selectareas(with:completion:))*