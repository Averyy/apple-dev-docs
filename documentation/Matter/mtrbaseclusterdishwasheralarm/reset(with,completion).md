# reset(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Resets active and latched alarms, where possible.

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
func reset(with params: MTRDishwasherAlarmClusterResetParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func reset(with params: MTRDishwasherAlarmClusterResetParams) async throws
```

```objc
- (void) resetWithParams:(MTRDishwasherAlarmClusterResetParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRDishwasherAlarmClusterResetParams`](../mtrdishwasheralarmclusterresetparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterdishwasheralarm/reset(with:completion:))*