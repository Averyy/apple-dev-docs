# MTRBaseDevice

**Framework**: Matter  
**Kind**: class  
**Role**: Class

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
class MTRBaseDevice
```

```objc
@interface MTRBaseDevice : NSObject
```

## Topics

### Initializers
- [init(nodeID: NSNumber, controller: MTRDeviceController)](./mtrbasedevice/init%28nodeid,controller%29.md)
### Instance Properties
- [var sessionTransportType: MTRTransportType](./mtrbasedevice/sessiontransporttype.md)
  The transport used by the current session with this device, or `MTRTransportTypeUndefined` if no session is currently active.
### Instance Methods
- [func deregisterReportHandlers(with: dispatch_queue_t, completion: () -> Void)](./mtrbasedevice/deregisterreporthandlers%28with,completion%29.md)
  Deregister all local report handlers for a remote device
- [func deregisterReportHandlers(withClientQueue: dispatch_queue_t, completion: () -> Void)](./mtrbasedevice/deregisterreporthandlers%28withclientqueue,completion%29.md)
- [func downloadLog(of: MTRDiagnosticLogType, timeout: TimeInterval, queue: dispatch_queue_t, completion: (URL?, (any Error)?) -> Void)](./mtrbasedevice/downloadlog%28of,timeout,queue,completion%29.md)
- [func invokeCommand(withEndpointID: NSNumber, clusterID: NSNumber, commandID: NSNumber, commandFields: Any, timedInvokeTimeout: NSNumber?, queue: dispatch_queue_t, completion: ([[String : Any]]?, (any Error)?) -> Void)](./mtrbasedevice/invokecommand%28withendpointid,clusterid,commandid,commandfields,timedinvoketimeout,queue,completion%29.md)
  Invokes a command at the specified command path.
- [func invokeCommand(withEndpointId: NSNumber, clusterId: NSNumber, commandId: NSNumber, commandFields: Any, timedInvokeTimeout: NSNumber?, clientQueue: dispatch_queue_t, completion: ([[String : Any]]?, (any Error)?) -> Void)](./mtrbasedevice/invokecommand%28withendpointid,clusterid,commandid,commandfields,timedinvoketimeout,clientqueue,completion%29.md)
- [func openCommissioningWindow(withDiscriminator: NSNumber, duration: NSNumber, queue: dispatch_queue_t, completion: (MTRSetupPayload?, (any Error)?) -> Void)](./mtrbasedevice/opencommissioningwindow%28withdiscriminator,duration,queue,completion%29.md)
  Opens a commissioning window on the device using a random setup passcode.
- [func openCommissioningWindow(withSetupPasscode: NSNumber, discriminator: NSNumber, duration: NSNumber, queue: dispatch_queue_t, completion: (MTRSetupPayload?, (any Error)?) -> Void)](./mtrbasedevice/opencommissioningwindow%28withsetuppasscode,discriminator,duration,queue,completion%29.md)
  Opens a commissioning window on the device using the specified setup passcode.
- [func readAttribute(withEndpointId: NSNumber?, clusterId: NSNumber?, attributeId: NSNumber?, params: MTRReadParams?, clientQueue: dispatch_queue_t, completion: ([[String : Any]]?, (any Error)?) -> Void)](./mtrbasedevice/readattribute%28withendpointid,clusterid,attributeid,params,clientqueue,completion%29.md)
- [func readAttributePaths([MTRAttributeRequestPath]?, eventPaths: [MTREventRequestPath]?, params: MTRReadParams?, queue: dispatch_queue_t, completion: ([[String : Any]]?, (any Error)?) -> Void)](./mtrbasedevice/readattributepaths%28_,eventpaths,params,queue,completion%29.md)
  Reads multiple attribute or event paths from the device.
- [func readAttributes(withEndpointID: NSNumber?, clusterID: NSNumber?, attributeID: NSNumber?, params: MTRReadParams?, queue: dispatch_queue_t, completion: ([[String : Any]]?, (any Error)?) -> Void)](./mtrbasedevice/readattributes%28withendpointid,clusterid,attributeid,params,queue,completion%29.md)
  Reads attributes from the device.
- [func readEvents(withEndpointID: NSNumber?, clusterID: NSNumber?, eventID: NSNumber?, params: MTRReadParams?, queue: dispatch_queue_t, completion: ([[String : Any]]?, (any Error)?) -> Void)](./mtrbasedevice/readevents%28withendpointid,clusterid,eventid,params,queue,completion%29.md)
  Reads events from the device.
- [func subscribe(toAttributePaths: [MTRAttributeRequestPath]?, eventPaths: [MTREventRequestPath]?, params: MTRSubscribeParams?, queue: dispatch_queue_t, reportHandler: MTRDeviceResponseHandler, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, resubscriptionScheduled: MTRDeviceResubscriptionScheduledHandler?)](./mtrbasedevice/subscribe%28toattributepaths,eventpaths,params,queue,reporthandler,subscriptionestablished,resubscriptionscheduled%29.md)
  Subscribes to multiple attribute or event paths.
- [func subscribe(with: dispatch_queue_t, minInterval: UInt16, maxInterval: UInt16, params: MTRSubscribeParams?, cacheContainer: MTRAttributeCacheContainer?, attributeReportHandler: MTRDeviceReportHandler?, eventReportHandler: MTRDeviceReportHandler?, errorHandler: MTRDeviceErrorHandler, subscriptionEstablished: (() -> Void)?, resubscriptionScheduled: MTRDeviceResubscriptionScheduledHandler?)](./mtrbasedevice/subscribe%28with,mininterval,maxinterval,params,cachecontainer,attributereporthandler,eventreporthandler,errorhandler,subscriptionestablished,resubscriptionscheduled%29.md)
  Deprecated MTRBaseDevice APIs.
- [func subscribe(with: dispatch_queue_t, params: MTRSubscribeParams, clusterStateCacheContainer: MTRClusterStateCacheContainer?, attributeReportHandler: MTRDeviceReportHandler?, eventReportHandler: MTRDeviceReportHandler?, errorHandler: MTRDeviceErrorHandler, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, resubscriptionScheduled: MTRDeviceResubscriptionScheduledHandler?)](./mtrbasedevice/subscribe%28with,params,clusterstatecachecontainer,attributereporthandler,eventreporthandler,errorhandler,subscriptionestablished,resubscriptionscheduled%29.md)
  Subscribe to receive attribute reports for everything (all endpoints, all clusters, all attributes, all events) on the device.
- [func subscribeAttribute(withEndpointId: NSNumber?, clusterId: NSNumber?, attributeId: NSNumber?, minInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, clientQueue: dispatch_queue_t, reportHandler: MTRDeviceResponseHandler, subscriptionEstablished: (() -> Void)?)](./mtrbasedevice/subscribeattribute%28withendpointid,clusterid,attributeid,mininterval,maxinterval,params,clientqueue,reporthandler,subscriptionestablished%29.md)
- [func subscribeToAttributes(withEndpointID: NSNumber?, clusterID: NSNumber?, attributeID: NSNumber?, params: MTRSubscribeParams?, queue: dispatch_queue_t, reportHandler: MTRDeviceResponseHandler, subscriptionEstablished: MTRSubscriptionEstablishedHandler?)](./mtrbasedevice/subscribetoattributes%28withendpointid,clusterid,attributeid,params,queue,reporthandler,subscriptionestablished%29.md)
  Subscribes to the specified attributes on the device.
- [func subscribeToEvents(withEndpointID: NSNumber?, clusterID: NSNumber?, eventID: NSNumber?, params: MTRSubscribeParams?, queue: dispatch_queue_t, reportHandler: MTRDeviceResponseHandler, subscriptionEstablished: MTRSubscriptionEstablishedHandler?)](./mtrbasedevice/subscribetoevents%28withendpointid,clusterid,eventid,params,queue,reporthandler,subscriptionestablished%29.md)
  Subscribes to the specified events on the device.
- [func writeAttribute(withEndpointID: NSNumber, clusterID: NSNumber, attributeID: NSNumber, value: Any, timedWriteTimeout: NSNumber?, queue: dispatch_queue_t, completion: ([[String : Any]]?, (any Error)?) -> Void)](./mtrbasedevice/writeattribute%28withendpointid,clusterid,attributeid,value,timedwritetimeout,queue,completion%29.md)
  Writes a value to the attribute at the specified attribute path.
- [func writeAttribute(withEndpointId: NSNumber, clusterId: NSNumber, attributeId: NSNumber, value: Any, timedWriteTimeout: NSNumber?, clientQueue: dispatch_queue_t, completion: ([[String : Any]]?, (any Error)?) -> Void)](./mtrbasedevice/writeattribute%28withendpointid,clusterid,attributeid,value,timedwritetimeout,clientqueue,completion%29.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbasedevice)*