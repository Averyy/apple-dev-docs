# close(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the valve to its closed position.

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
func close(with params: MTRValveConfigurationAndControlClusterCloseParams?, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func close(with params: MTRValveConfigurationAndControlClusterCloseParams?) async throws
```

```objc
- (void) closeWithParams:(MTRValveConfigurationAndControlClusterCloseParams *) params completion:(MTRStatusCompletion) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRValveConfigurationAndControlClusterCloseParams`](../mtrvalveconfigurationandcontrolclustercloseparams.md) object. Pass `nil` if the command doesn’t require any properties from the parameter type.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustervalveconfigurationandcontrol/close(with:completion:))*