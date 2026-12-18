# off(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Turns the device off.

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
func off(with params: MTROnOffClusterOffParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func off(with params: MTROnOffClusterOffParams?) async throws
```

```objc
- (void) offWithParams:(MTROnOffClusterOffParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The exact meaning of the off state depends on the device. If the device supports the Lighting feature, it also sets the `OnTime` attribute to 0.

## Parameters

- `params`: The parameters of the command, as an [`MTROnOffClusterOffParams`](../mtronoffclusteroffparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteronoff/off(with:completion:))*