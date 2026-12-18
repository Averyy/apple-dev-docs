# queryImage(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Asks the over-the-air (OTA) provider to find a software image matching the requestor’s constraints.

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
func queryImage(with params: MTROTASoftwareUpdateProviderClusterQueryImageParams, completion: @escaping @Sendable (MTROTASoftwareUpdateProviderClusterQueryImageResponseParams?, (any Error)?) -> Void)
```

```swift
func queryImage(with params: MTROTASoftwareUpdateProviderClusterQueryImageParams) async throws -> MTROTASoftwareUpdateProviderClusterQueryImageResponseParams
```

```objc
- (void) queryImageWithParams:(MTROTASoftwareUpdateProviderClusterQueryImageParams *) params completion:(void (^)(MTROTASoftwareUpdateProviderClusterQueryImageResponseParams *data, NSError *error)) completion;
```

## Discussion

The OTA provider attempts to find an updated software image matching the constraints the OTA requestor provides in the payload properties.

## Parameters

- `params`: The parameters of the command, as an [`MTROTASoftwareUpdateProviderClusterQueryImageParams`](../mtrotasoftwareupdateproviderclusterqueryimageparams-8z02b.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the handler receives a response, an [`MTROTASoftwareUpdateProviderClusterQueryImageResponseParams`](../mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt.md) parameter. The `status` property of the response tells you whether the OTA provider has an update available.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterotasoftwareupdateprovider-8bnit/queryimage(with:completion:))*