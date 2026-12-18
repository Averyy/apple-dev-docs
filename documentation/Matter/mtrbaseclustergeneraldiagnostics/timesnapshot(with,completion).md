# timeSnapshot(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Obtains a correlated view of the server’s system time and wall-clock time.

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
func timeSnapshot(with params: MTRGeneralDiagnosticsClusterTimeSnapshotParams?, completion: @escaping @Sendable (MTRGeneralDiagnosticsClusterTimeSnapshotResponseParams?, (any Error)?) -> Void)
```

```swift
func timeSnapshot(with params: MTRGeneralDiagnosticsClusterTimeSnapshotParams?) async throws -> MTRGeneralDiagnosticsClusterTimeSnapshotResponseParams
```

```objc
- (void) timeSnapshotWithParams:(MTRGeneralDiagnosticsClusterTimeSnapshotParams *) params completion:(void (^)(MTRGeneralDiagnosticsClusterTimeSnapshotResponseParams *data, NSError *error)) completion;
```

## Discussion

The response contains the server’s system time and, if the server has a synchronized wall clock, its wall-clock time.

## Parameters

- `params`: The parameters of the command, as an [`MTRGeneralDiagnosticsClusterTimeSnapshotParams`](../mtrgeneraldiagnosticsclustertimesnapshotparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRGeneralDiagnosticsClusterTimeSnapshotResponseParams`](../mtrgeneraldiagnosticsclustertimesnapshotresponseparams.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustergeneraldiagnostics/timesnapshot(with:completion:))*