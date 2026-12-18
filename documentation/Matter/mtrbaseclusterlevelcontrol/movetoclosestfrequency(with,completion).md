# moveToClosestFrequency(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the frequency of the device.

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
func moveToClosestFrequency(with params: MTRLevelControlClusterMoveToClosestFrequencyParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func moveToClosestFrequency(with params: MTRLevelControlClusterMoveToClosestFrequencyParams) async throws
```

```objc
- (void) moveToClosestFrequencyWithParams:(MTRLevelControlClusterMoveToClosestFrequencyParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command moves the frequency to the value you request, or to the closest value the device supports when there isn’t an exact match.

## Parameters

- `params`: An [`MTRLevelControlClusterMoveToClosestFrequencyParams`](../mtrlevelcontrolclustermovetoclosestfrequencyparams.md) object that contains the command’s parameters, including the target frequency.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterlevelcontrol/movetoclosestfrequency(with:completion:))*