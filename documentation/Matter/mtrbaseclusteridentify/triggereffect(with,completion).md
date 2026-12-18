# triggerEffect(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Triggers a visual effect, such as a blink, to help a person find the device.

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
func triggerEffect(with params: MTRIdentifyClusterTriggerEffectParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func triggerEffect(with params: MTRIdentifyClusterTriggerEffectParams) async throws
```

```objc
- (void) triggerEffectWithParams:(MTRIdentifyClusterTriggerEffectParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: An [`MTRIdentifyClusterTriggerEffectParams`](../mtridentifyclustertriggereffectparams.md) object that contains the command’s parameters, including the effect identifier and its variant.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteridentify/triggereffect(with:completion:))*