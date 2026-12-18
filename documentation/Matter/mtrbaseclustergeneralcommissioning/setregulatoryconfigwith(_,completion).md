# setRegulatoryConfigWith(_:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Sets the regulatory configuration for the device.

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
func setRegulatoryConfigWith(_ params: MTRGeneralCommissioningClusterSetRegulatoryConfigParams, completion: @escaping @Sendable (MTRGeneralCommissioningClusterSetRegulatoryConfigResponseParams?, (any Error)?) -> Void)
```

```swift
func setRegulatoryConfigWith(_ params: MTRGeneralCommissioningClusterSetRegulatoryConfigParams) async throws -> MTRGeneralCommissioningClusterSetRegulatoryConfigResponseParams
```

```objc
- (void) setRegulatoryConfigWithParams:(MTRGeneralCommissioningClusterSetRegulatoryConfigParams *) params completion:(void (^)(MTRGeneralCommissioningClusterSetRegulatoryConfigResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTRGeneralCommissioningClusterSetRegulatoryConfigParams`](../mtrgeneralcommissioningclustersetregulatoryconfigparams.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTRGeneralCommissioningClusterSetRegulatoryConfigResponseParams`](../mtrgeneralcommissioningclustersetregulatoryconfigresponseparams.md) parameter. A device that rejects the command reports that in the `errorCode` property of the response, so check `errorCode` to confirm that the device accepts the regulatory configuration.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclustergeneralcommissioning/setregulatoryconfigwith(_:completion:))*