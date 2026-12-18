# toggle(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Switches the device between its on and off states.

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
func toggle(with params: MTROnOffClusterToggleParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func toggle(with params: MTROnOffClusterToggleParams?) async throws
```

```objc
- (void) toggleWithParams:(MTROnOffClusterToggleParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

If the device supports the Lighting feature, the following also applies. When the `OnOff` attribute is false and the `OnTime` attribute is 0, the device also sets the `OffWaitTime` attribute to 0. When the `OnOff` attribute is true, the device sets the `OnTime` attribute to 0.

## Parameters

- `params`: The parameters of the command, as an [`MTROnOffClusterToggleParams`](../mtronoffclustertoggleparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteronoff/toggle(with:completion:))*