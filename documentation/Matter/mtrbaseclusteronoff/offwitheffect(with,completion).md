# offWithEffect(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Turns the device off with a fading effect.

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
func offWithEffect(with params: MTROnOffClusterOffWithEffectParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func offWithEffect(with params: MTROnOffClusterOffWithEffectParams) async throws
```

```objc
- (void) offWithEffectWithParams:(MTROnOffClusterOffWithEffectParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The device turns off with a visual transition, such as a gradual dimming, instead of switching off immediately.

## Parameters

- `params`: An [`MTROnOffClusterOffWithEffectParams`](../mtronoffclusteroffwitheffectparams.md) object that contains the command’s parameters, including the effect identifier and its variant.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusteronoff/offwitheffect(with:completion:))*