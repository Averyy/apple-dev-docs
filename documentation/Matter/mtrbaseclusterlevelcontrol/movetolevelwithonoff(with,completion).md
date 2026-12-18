# moveToLevelWithOnOff(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the level of the device, and may turn it on or off.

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
func moveToLevelWithOnOff(with params: MTRLevelControlClusterMoveToLevelWithOnOffParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func moveToLevelWithOnOff(with params: MTRLevelControlClusterMoveToLevelWithOnOffParams) async throws
```

```objc
- (void) moveToLevelWithOnOffWithParams:(MTRLevelControlClusterMoveToLevelWithOnOffParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The command has the same effect as [`moveToLevel(with:completion:)`](./movetolevel%28with,completion%29.md), and additionally affects the `OnOff` attribute of the On/Off cluster.

## Parameters

- `params`: An [`MTRLevelControlClusterMoveToLevelWithOnOffParams`](../mtrlevelcontrolclustermovetolevelwithonoffparams.md) object that contains the command’s parameters, including the target level and the transition time.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterlevelcontrol/movetolevelwithonoff(with:completion:))*