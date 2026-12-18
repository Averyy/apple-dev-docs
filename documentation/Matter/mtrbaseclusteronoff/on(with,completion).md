# on(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Turns the device on.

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
func on(with params: MTROnOffClusterOnParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func on(with params: MTROnOffClusterOnParams?) async throws
```

```objc
- (void) onWithParams:(MTROnOffClusterOnParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The exact meaning of the on state depends on the device. If the device supports the Lighting feature and its `OnTime` attribute is 0, it also sets the `OffWaitTime` attribute to 0.

## Parameters

- `params`: The parameters of the command, as an [`MTROnOffClusterOnParams`](../mtronoffclusteronparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteronoff/on(with:completion:))*