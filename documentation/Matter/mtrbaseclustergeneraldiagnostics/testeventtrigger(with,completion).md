# testEventTrigger(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Triggers a test-plan-specific event for certification testing.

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
func testEventTrigger(with params: MTRGeneralDiagnosticsClusterTestEventTriggerParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func testEventTrigger(with params: MTRGeneralDiagnosticsClusterTestEventTriggerParams) async throws
```

```objc
- (void) testEventTriggerWithParams:(MTRGeneralDiagnosticsClusterTestEventTriggerParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

Devices support this command so that certification tests can trigger test-plan-specific events, which helps automate device interactions for some certification test cases.

## Parameters

- `params`: The parameters of the command, as an [`MTRGeneralDiagnosticsClusterTestEventTriggerParams`](../mtrgeneraldiagnosticsclustertesteventtriggerparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustergeneraldiagnostics/testeventtrigger(with:completion:))*