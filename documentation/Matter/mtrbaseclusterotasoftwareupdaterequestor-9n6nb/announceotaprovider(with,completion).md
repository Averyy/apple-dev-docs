# announceOTAProvider(with:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Announces the presence of a particular over-the-air (OTA) provider.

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
func announceOTAProvider(with params: MTROTASoftwareUpdateRequestorClusterAnnounceOTAProviderParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
func announceOTAProvider(with params: MTROTASoftwareUpdateRequestorClusterAnnounceOTAProviderParams) async throws
```

```objc
- (void) announceOTAProviderWithParams:(MTROTASoftwareUpdateRequestorClusterAnnounceOTAProviderParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

Administrators can invoke this command.

## Parameters

- `params`: The parameters of the command, as an [`MTROTASoftwareUpdateRequestorClusterAnnounceOTAProviderParams`](../mtrotasoftwareupdaterequestorclusterannounceotaproviderparams-8dobu.md) object.
- `completion`: A handler that the framework calls when the command finishes. If the command fails, the handler receives an error; otherwise, the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterotasoftwareupdaterequestor-9n6nb/announceotaprovider(with:completion:))*