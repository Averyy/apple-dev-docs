# applyUpdateRequest(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Asks the over-the-air (OTA) provider what to do next with a downloaded software image.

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
func applyUpdateRequest(with params: MTROTASoftwareUpdateProviderClusterApplyUpdateRequestParams, completion: @escaping @Sendable (MTROTASoftwareUpdateProviderClusterApplyUpdateResponseParams?, (any Error)?) -> Void)
```

```swift
func applyUpdateRequest(with params: MTROTASoftwareUpdateProviderClusterApplyUpdateRequestParams) async throws -> MTROTASoftwareUpdateProviderClusterApplyUpdateResponseParams
```

```objc
- (void) applyUpdateRequestWithParams:(MTROTASoftwareUpdateProviderClusterApplyUpdateRequestParams *) params completion:(void (^)(MTROTASoftwareUpdateProviderClusterApplyUpdateResponseParams *data, NSError *error)) completion;
```

## Parameters

- `params`: The parameters of the command, as an [`MTROTASoftwareUpdateProviderClusterApplyUpdateRequestParams`](../mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-1mlcr.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTROTASoftwareUpdateProviderClusterApplyUpdateResponseParams`](../mtrotasoftwareupdateproviderclusterapplyupdateresponseparams-36zc9.md) parameter.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterotasoftwareupdateprovider-8bnit/applyupdaterequest(with:completion:))*