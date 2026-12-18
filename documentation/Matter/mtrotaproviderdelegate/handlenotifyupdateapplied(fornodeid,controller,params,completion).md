# handleNotifyUpdateApplied(forNodeID:controller:params:completion:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Tells the delegate that a node sent a NotifyUpdateApplied command.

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
optional func handleNotifyUpdateApplied(forNodeID nodeID: NSNumber, controller: MTRDeviceController, params: MTROTASoftwareUpdateProviderClusterNotifyUpdateAppliedParams, completion: @escaping @Sendable ((any Error)?) -> Void)
```

```swift
optional func handleNotifyUpdateApplied(forNodeID nodeID: NSNumber, controller: MTRDeviceController, params: MTROTASoftwareUpdateProviderClusterNotifyUpdateAppliedParams) async throws
```

```objc
- (void) handleNotifyUpdateAppliedForNodeID:(NSNumber *) nodeID controller:(MTRDeviceController *) controller params:(MTROTASoftwareUpdateProviderClusterNotifyUpdateAppliedParams *) params completion:(MTRStatusCompletion) completion;
```

## Discussion

The `controller` parameter identifies the fabric the node is on, and `nodeID` identifies the node within that fabric.

If you pass a non-`nil` error to `completion`, the controller converts it into an error response to the client. Otherwise, the controller sends a success response.

## Parameters

- `nodeID`: The ID of the node that sent the request.
- `controller`: The controller for the fabric that the node is on.
- `params`: The command’s parameters, as an [`MTROTASoftwareUpdateProviderClusterNotifyUpdateAppliedParams`](../mtrotasoftwareupdateproviderclusternotifyupdateappliedparams-5eau8.md) object.
- `completion`: A handler that you call when you finish handling the command. If it fails, pass an error; otherwise, pass `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotaproviderdelegate/handlenotifyupdateapplied(fornodeid:controller:params:completion:))*