# moveToLevel(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the level of the device.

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
func moveToLevel(with params: MTRLevelControlClusterMoveToLevelParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func moveToLevel(with params: MTRLevelControlClusterMoveToLevelParams) async throws
```

```objc
- (void) moveToLevelWithParams:(MTRLevelControlClusterMoveToLevelParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command moves the level to a target value over a transition time.

## Parameters

- `params`: An [`MTRLevelControlClusterMoveToLevelParams`](../mtrlevelcontrolclustermovetolevelparams.md) object that contains the command’s parameters, including the target level and the transition time.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterlevelcontrol/movetolevel(with:completion:))*