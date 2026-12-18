# setTrustedTimeSourceWith(_:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the node’s trusted time source.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+
- macOS 15.4+
- tvOS 18.4+
- visionOS 2.4+
- watchOS 11.4+

## Declaration

```swift
func setTrustedTimeSourceWith(_ params: MTRTimeSynchronizationClusterSetTrustedTimeSourceParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func setTrustedTimeSourceWith(_ params: MTRTimeSynchronizationClusterSetTrustedTimeSourceParams) async throws
```

```objc
- (void) setTrustedTimeSourceWithParams:(MTRTimeSynchronizationClusterSetTrustedTimeSourceParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

Sets the `TrustedTimeSource` attribute.

## Parameters

- `params`: The parameters of the command, as an [`MTRTimeSynchronizationClusterSetTrustedTimeSourceParams`](../mtrtimesynchronizationclustersettrustedtimesourceparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustertimesynchronization/settrustedtimesourcewith(_:completion:))*