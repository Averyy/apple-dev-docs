# MTROTAProviderDelegate

**Framework**: Matter  
**Kind**: protocol  
**Role**: Protocol

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+
- watchOS 9.0+

## Declaration

```swift
protocol MTROTAProviderDelegate : NSObjectProtocol
```

```objc
@protocol MTROTAProviderDelegate <NSObject>
```

## Topics

### Instance Methods
- [func handleApplyUpdateRequest(forNodeID: NSNumber, controller: MTRDeviceController, params: MTROTASoftwareUpdateProviderClusterApplyUpdateRequestParams, completion: (MTROTASoftwareUpdateProviderClusterApplyUpdateResponseParams?, (any Error)?) -> Void)](./mtrotaproviderdelegate/handleapplyupdaterequest%28fornodeid,controller,params,completion%29.md)
  Tells the delegate that a node sent an ApplyUpdateRequest command.
- [func handleApplyUpdateRequest(forNodeID: NSNumber, controller: MTRDeviceController, params: MTROtaSoftwareUpdateProviderClusterApplyUpdateRequestParams, completionHandler: (MTROtaSoftwareUpdateProviderClusterApplyUpdateResponseParams?, (any Error)?) -> Void)](./mtrotaproviderdelegate/handleapplyupdaterequest%28fornodeid,controller,params,completionhandler%29.md)
- [func handleBDXQuery(forNodeID: NSNumber, controller: MTRDeviceController, blockSize: NSNumber, blockIndex: NSNumber, bytesToSkip: NSNumber, completion: (Data?, Bool) -> Void)](./mtrotaproviderdelegate/handlebdxquery%28fornodeid,controller,blocksize,blockindex,bytestoskip,completion%29.md)
  Tells the delegate that a node sent a Bulk Data Exchange (BDX) Query message.
- [func handleBDXQuery(forNodeID: NSNumber, controller: MTRDeviceController, blockSize: NSNumber, blockIndex: NSNumber, bytesToSkip: NSNumber, completionHandler: (Data?, Bool) -> Void)](./mtrotaproviderdelegate/handlebdxquery%28fornodeid,controller,blocksize,blockindex,bytestoskip,completionhandler%29.md)
- [func handleBDXTransferSessionBegin(forNodeID: NSNumber, controller: MTRDeviceController, fileDesignator: String, offset: NSNumber, completion: ((any Error)?) -> Void)](./mtrotaproviderdelegate/handlebdxtransfersessionbegin%28fornodeid,controller,filedesignator,offset,completion%29.md)
  Tells the delegate that a Bulk Data Exchange (BDX) transfer session begins for a node.
- [func handleBDXTransferSessionBegin(forNodeID: NSNumber, controller: MTRDeviceController, fileDesignator: String, offset: NSNumber, completionHandler: ((any Error)?) -> Void)](./mtrotaproviderdelegate/handlebdxtransfersessionbegin%28fornodeid,controller,filedesignator,offset,completionhandler%29.md)
- [func handleBDXTransferSessionEnd(forNodeID: NSNumber, controller: MTRDeviceController, error: (any Error)?)](./mtrotaproviderdelegate/handlebdxtransfersessionend%28fornodeid,controller,error%29.md)
- [func handleNotifyUpdateApplied(forNodeID: NSNumber, controller: MTRDeviceController, params: MTROTASoftwareUpdateProviderClusterNotifyUpdateAppliedParams, completion: ((any Error)?) -> Void)](./mtrotaproviderdelegate/handlenotifyupdateapplied%28fornodeid,controller,params,completion%29.md)
  Tells the delegate that a node sent a NotifyUpdateApplied command.
- [func handleNotifyUpdateApplied(forNodeID: NSNumber, controller: MTRDeviceController, params: MTROtaSoftwareUpdateProviderClusterNotifyUpdateAppliedParams, completionHandler: ((any Error)?) -> Void)](./mtrotaproviderdelegate/handlenotifyupdateapplied%28fornodeid,controller,params,completionhandler%29.md)
- [func handleQueryImage(forNodeID: NSNumber, controller: MTRDeviceController, params: MTROTASoftwareUpdateProviderClusterQueryImageParams, completion: (MTROTASoftwareUpdateProviderClusterQueryImageResponseParams?, (any Error)?) -> Void)](./mtrotaproviderdelegate/handlequeryimage%28fornodeid,controller,params,completion%29.md)
  Tells the delegate that a node sent a QueryImage command.
- [func handleQueryImage(forNodeID: NSNumber, controller: MTRDeviceController, params: MTROtaSoftwareUpdateProviderClusterQueryImageParams, completionHandler: (MTROtaSoftwareUpdateProviderClusterQueryImageResponseParams?, (any Error)?) -> Void)](./mtrotaproviderdelegate/handlequeryimage%28fornodeid,controller,params,completionhandler%29.md)
- [func handleBDXTransferSessionEnd(forNodeID: NSNumber, controller: MTRDeviceController, metrics: MTRMetrics, error: (any Error)?)](./mtrotaproviderdelegate/handlebdxtransfersessionend%28fornodeid,controller,metrics,error%29.md)
  Notify the delegate when a BDX Session ends for some node.  The controller identifies the fabric the node is on, and the nodeID identifies the node within that fabric.

## Relationships

### Inherits From
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotaproviderdelegate)*