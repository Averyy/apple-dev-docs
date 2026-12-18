# handleQueryImage(forNodeID:controller:params:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Tells the delegate that a node sent a QueryImage command.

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
optional func handleQueryImage(forNodeID nodeID: NSNumber, controller: MTRDeviceController, params: MTROTASoftwareUpdateProviderClusterQueryImageParams, completion: @escaping @Sendable (MTROTASoftwareUpdateProviderClusterQueryImageResponseParams?, (any Error)?) -> Void)
```

```swift
optional func handleQueryImage(forNodeID nodeID: NSNumber, controller: MTRDeviceController, params: MTROTASoftwareUpdateProviderClusterQueryImageParams) async throws -> MTROTASoftwareUpdateProviderClusterQueryImageResponseParams
```

```objc
- (void) handleQueryImageForNodeID:(NSNumber *) nodeID controller:(MTRDeviceController *) controller params:(MTROTASoftwareUpdateProviderClusterQueryImageParams *) params completion:(void (^)(MTROTASoftwareUpdateProviderClusterQueryImageResponseParams *data, NSError *error)) completion;
```

## Discussion

The `controller` parameter identifies the fabric the node is on, and `nodeID` identifies the node within that fabric.

If you pass a non-`nil` error to `completion`, the controller converts it into an error response to the client. Otherwise, pass non-`nil` data, and the controller returns it to the client.

When providing an over-the-air (OTA) image, set the `imageURI` in the [`MTROTASoftwareUpdateProviderClusterQueryImageResponseParams`](../mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt.md) to the file designator of the image. When you call the completion, the framework creates the right Bulk Data Exchange (BDX) URI from that file designator, as needed. The file designator that you return here through `imageURI` is the same as the file designator that the controller passes to [`handleBDXTransferSessionBegin(forNodeID:controller:fileDesignator:offset:completion:)`](./handlebdxtransfersessionbegin%28fornodeid,controller,filedesignator,offset,completion%29.md).

## Parameters

- `nodeID`: The ID of the node that sent the request.
- `controller`: The controller for the fabric that the node is on.
- `params`: The command’s parameters, as an [`MTROTASoftwareUpdateProviderClusterQueryImageParams`](../mtrotasoftwareupdateproviderclusterqueryimageparams-8z02b.md) object.
- `completion`: A handler that you call with the response, an [`MTROTASoftwareUpdateProviderClusterQueryImageResponseParams`](../mtrotasoftwareupdateproviderclusterqueryimageresponseparams-6wuvt.md) object, or with an error. Pass a non-`nil` response when the error is `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotaproviderdelegate/handlequeryimage(fornodeid:controller:params:completion:))*