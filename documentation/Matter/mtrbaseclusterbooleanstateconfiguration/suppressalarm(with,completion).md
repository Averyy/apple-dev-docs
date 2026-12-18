# suppressAlarm(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Suppresses the specified alarm modes.

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
func suppressAlarm(with params: MTRBooleanStateConfigurationClusterSuppressAlarmParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func suppressAlarm(with params: MTRBooleanStateConfigurationClusterSuppressAlarmParams) async throws
```

```objc
- (void) suppressAlarmWithParams:(MTRBooleanStateConfigurationClusterSuppressAlarmParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRBooleanStateConfigurationClusterSuppressAlarmParams`](../mtrbooleanstateconfigurationclustersuppressalarmparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterbooleanstateconfiguration/suppressalarm(with:completion:))*