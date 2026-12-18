# handleApplyUpdateRequest(forNodeID:controller:params:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Tells the delegate that a node sent an ApplyUpdateRequest command.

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
optional func handleApplyUpdateRequest(forNodeID nodeID: NSNumber, controller: MTRDeviceController, params: MTROTASoftwareUpdateProviderClusterApplyUpdateRequestParams, completion: @escaping @Sendable (MTROTASoftwareUpdateProviderClusterApplyUpdateResponseParams?, (any Error)?) -> Void)
```

```swift
optional func handleApplyUpdateRequest(forNodeID nodeID: NSNumber, controller: MTRDeviceController, params: MTROTASoftwareUpdateProviderClusterApplyUpdateRequestParams) async throws -> MTROTASoftwareUpdateProviderClusterApplyUpdateResponseParams
```

```objc
- (void) handleApplyUpdateRequestForNodeID:(NSNumber *) nodeID controller:(MTRDeviceController *) controller params:(MTROTASoftwareUpdateProviderClusterApplyUpdateRequestParams *) params completion:(void (^)(MTROTASoftwareUpdateProviderClusterApplyUpdateResponseParams *data, NSError *error)) completion;
```

## Discussion

The `controller` parameter identifies the fabric the node is on, and `nodeID` identifies the node within that fabric.

If you pass a non-`nil` error to `completion`, the controller converts it into an error response to the client. Otherwise, pass non-`nil` data, and the controller returns it to the client.

## Parameters

- `nodeID`: The ID of the node that sent the request.
- `controller`: The controller for the fabric that the node is on.
- `params`: The command’s parameters, as an [`MTROTASoftwareUpdateProviderClusterApplyUpdateRequestParams`](../mtrotasoftwareupdateproviderclusterapplyupdaterequestparams-1mlcr.md) object.
- `completion`: A handler that you call with the response, an [`MTROTASoftwareUpdateProviderClusterApplyUpdateResponseParams`](../mtrotasoftwareupdateproviderclusterapplyupdateresponseparams-36zc9.md) object, or with an error. Pass a non-`nil` response when the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotaproviderdelegate/handleapplyupdaterequest(fornodeid:controller:params:completion:))*