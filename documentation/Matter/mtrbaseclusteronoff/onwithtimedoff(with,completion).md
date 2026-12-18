# onWithTimedOff(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Turns the device on for a set length of time.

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
func onWithTimedOff(with params: MTROnOffClusterOnWithTimedOffParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func onWithTimedOff(with params: MTROnOffClusterOnWithTimedOffParams) async throws
```

```objc
- (void) onWithTimedOffWithParams:(MTROnOffClusterOnWithTimedOffParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

After the on time elapses, the device turns off. During a guard period that follows, the device ignores further timed-on commands, so they can’t turn it back on.

## Parameters

- `params`: An [`MTROnOffClusterOnWithTimedOffParams`](../mtronoffclusteronwithtimedoffparams.md) object that contains the command’s parameters, including the on time and the off-wait time.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteronoff/onwithtimedoff(with:completion:))*