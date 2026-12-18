# step(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Adjusts the level of the device.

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
func step(with params: MTRLevelControlClusterStepParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func step(with params: MTRLevelControlClusterStepParams) async throws
```

```objc
- (void) stepWithParams:(MTRLevelControlClusterStepParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command changes the level by a relative step over a transition time.

## Parameters

- `params`: An [`MTRLevelControlClusterStepParams`](../mtrlevelcontrolclusterstepparams.md) object that contains the command’s parameters, including the step size and the transition time.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterlevelcontrol/step(with:completion:))*