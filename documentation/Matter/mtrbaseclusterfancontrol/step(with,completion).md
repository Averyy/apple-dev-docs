# step(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Speeds up or slows down the fan in steps, without requiring the client to know the fan speed.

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
func step(with params: MTRFanControlClusterStepParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func step(with params: MTRFanControlClusterStepParams) async throws
```

```objc
- (void) stepWithParams:(MTRFanControlClusterStepParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRFanControlClusterStepParams`](../mtrfancontrolclusterstepparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterfancontrol/step(with:completion:))*