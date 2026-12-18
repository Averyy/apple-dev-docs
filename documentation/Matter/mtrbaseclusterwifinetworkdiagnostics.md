# MTRBaseClusterWiFiNetworkDiagnostics

**Framework**: Matter  
**Kind**: class  
**Role**: Class

An interface to the Wi-Fi network diagnostic metrics that a node provides for diagnosing problems.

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
class MTRBaseClusterWiFiNetworkDiagnostics
```

```objc
@interface MTRBaseClusterWiFiNetworkDiagnostics : MTRGenericBaseCluster
```

## Overview

The Wi-Fi Network Diagnostics cluster provides standardized diagnostics metrics that a node can use to help a user or an administrative node diagnose potential problems.

Use this class to read the attributes of this cluster and send its commands to one endpoint of a node. Create an instance with [`init(device:endpointID:queue:)`](./mtrbaseclusterwifinetworkdiagnostics/init%28device,endpointid,queue%29.md), passing the [`MTRBaseDevice`](./mtrbasedevice.md) that represents the node, the ID of the endpoint, and the queue on which the framework calls your completion handlers.

## Topics

### Initializers
- [init?(device: MTRBaseDevice, endpoint: UInt16, queue: dispatch_queue_t)](./mtrbaseclusterwifinetworkdiagnostics/init%28device,endpoint,queue%29.md)
- [init?(device: MTRBaseDevice, endpointID: NSNumber, queue: dispatch_queue_t)](./mtrbaseclusterwifinetworkdiagnostics/init%28device,endpointid,queue%29.md)
  For all instance methods (reads, writes, commands) that take a completion, the completion will be called on the provided queue.
### Instance Methods
- [func readAttributeAcceptedCommandList(completion: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeacceptedcommandlist%28completion%29.md)
- [func readAttributeAcceptedCommandList(completionHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeacceptedcommandlist%28completionhandler%29.md)
- [func readAttributeAttributeList(completion: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeattributelist%28completion%29.md)
- [func readAttributeAttributeList(completionHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeattributelist%28completionhandler%29.md)
- [func readAttributeBSSID(completion: (Data?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributebssid%28completion%29.md)
- [func readAttributeBeaconLostCount(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributebeaconlostcount%28completion%29.md)
- [func readAttributeBeaconLostCount(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributebeaconlostcount%28completionhandler%29.md)
- [func readAttributeBeaconRxCount(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributebeaconrxcount%28completion%29.md)
- [func readAttributeBeaconRxCount(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributebeaconrxcount%28completionhandler%29.md)
- [func readAttributeBssid(completionHandler: (Data?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributebssid%28completionhandler%29.md)
- [func readAttributeChannelNumber(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributechannelnumber%28completion%29.md)
- [func readAttributeChannelNumber(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributechannelnumber%28completionhandler%29.md)
- [func readAttributeClusterRevision(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeclusterrevision%28completion%29.md)
- [func readAttributeClusterRevision(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeclusterrevision%28completionhandler%29.md)
- [func readAttributeCurrentMaxRate(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributecurrentmaxrate%28completion%29.md)
- [func readAttributeCurrentMaxRate(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributecurrentmaxrate%28completionhandler%29.md)
- [func readAttributeFeatureMap(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributefeaturemap%28completion%29.md)
- [func readAttributeFeatureMap(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributefeaturemap%28completionhandler%29.md)
- [func readAttributeGeneratedCommandList(completion: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributegeneratedcommandlist%28completion%29.md)
- [func readAttributeGeneratedCommandList(completionHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributegeneratedcommandlist%28completionhandler%29.md)
- [func readAttributeOverrunCount(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeoverruncount%28completion%29.md)
- [func readAttributeOverrunCount(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeoverruncount%28completionhandler%29.md)
- [func readAttributePacketMulticastRxCount(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketmulticastrxcount%28completion%29.md)
- [func readAttributePacketMulticastRxCount(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketmulticastrxcount%28completionhandler%29.md)
- [func readAttributePacketMulticastTxCount(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketmulticasttxcount%28completion%29.md)
- [func readAttributePacketMulticastTxCount(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketmulticasttxcount%28completionhandler%29.md)
- [func readAttributePacketUnicastRxCount(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketunicastrxcount%28completion%29.md)
- [func readAttributePacketUnicastRxCount(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketunicastrxcount%28completionhandler%29.md)
- [func readAttributePacketUnicastTxCount(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketunicasttxcount%28completion%29.md)
- [func readAttributePacketUnicastTxCount(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketunicasttxcount%28completionhandler%29.md)
- [func readAttributeRSSI(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributerssi%28completion%29.md)
- [func readAttributeRssi(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributerssi%28completionhandler%29.md)
- [func readAttributeSecurityType(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributesecuritytype%28completion%29.md)
- [func readAttributeSecurityType(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributesecuritytype%28completionhandler%29.md)
- [func readAttributeWiFiVersion(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributewifiversion%28completion%29.md)
- [func readAttributeWiFiVersion(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributewifiversion%28completionhandler%29.md)
- [func resetCounts(completion: ((any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/resetcounts%28completion%29.md)
- [func resetCounts(completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/resetcounts%28completionhandler%29.md)
- [func resetCounts(with: MTRWiFiNetworkDiagnosticsClusterResetCountsParams?, completion: ((any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/resetcounts%28with,completion%29.md)
  Resets the count attributes.
- [func resetCounts(with: MTRWiFiNetworkDiagnosticsClusterResetCountsParams?, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/resetcounts%28with,completionhandler%29.md)
- [func subscribeAttributeAcceptedCommandList(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributeacceptedcommandlist%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeAcceptedCommandList(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributeacceptedcommandlist%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeAttributeList(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributeattributelist%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeAttributeList(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributeattributelist%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeBSSID(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (Data?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributebssid%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeBeaconLostCount(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributebeaconlostcount%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeBeaconLostCount(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributebeaconlostcount%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeBeaconRxCount(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributebeaconrxcount%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeBeaconRxCount(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributebeaconrxcount%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeBssid(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (Data?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributebssid%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeChannelNumber(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributechannelnumber%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeChannelNumber(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributechannelnumber%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeClusterRevision(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributeclusterrevision%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeClusterRevision(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributeclusterrevision%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeCurrentMaxRate(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributecurrentmaxrate%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeCurrentMaxRate(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributecurrentmaxrate%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeFeatureMap(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributefeaturemap%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeFeatureMap(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributefeaturemap%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeGeneratedCommandList(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributegeneratedcommandlist%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeGeneratedCommandList(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributegeneratedcommandlist%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeOverrunCount(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributeoverruncount%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeOverrunCount(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributeoverruncount%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributePacketMulticastRxCount(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributepacketmulticastrxcount%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributePacketMulticastRxCount(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributepacketmulticastrxcount%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributePacketMulticastTxCount(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributepacketmulticasttxcount%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributePacketMulticastTxCount(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributepacketmulticasttxcount%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributePacketUnicastRxCount(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributepacketunicastrxcount%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributePacketUnicastRxCount(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributepacketunicastrxcount%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributePacketUnicastTxCount(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributepacketunicasttxcount%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributePacketUnicastTxCount(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributepacketunicasttxcount%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeRSSI(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributerssi%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeRssi(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributerssi%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeSecurityType(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributesecuritytype%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeSecurityType(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributesecuritytype%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeWiFiVersion(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributewifiversion%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeWiFiVersion(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/subscribeattributewifiversion%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
### Type Methods
- [class func readAttributeAcceptedCommandList(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeacceptedcommandlist%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeAcceptedCommandList(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeacceptedcommandlist%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeAttributeList(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeattributelist%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeAttributeList(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeattributelist%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeBSSID(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (Data?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributebssid%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeBeaconLostCount(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributebeaconlostcount%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeBeaconLostCount(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributebeaconlostcount%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeBeaconRxCount(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributebeaconrxcount%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeBeaconRxCount(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributebeaconrxcount%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeBssid(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (Data?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributebssid%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeChannelNumber(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributechannelnumber%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeChannelNumber(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributechannelnumber%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeClusterRevision(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeclusterrevision%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeClusterRevision(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeclusterrevision%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeCurrentMaxRate(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributecurrentmaxrate%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeCurrentMaxRate(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributecurrentmaxrate%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeFeatureMap(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributefeaturemap%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeFeatureMap(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributefeaturemap%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeGeneratedCommandList(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributegeneratedcommandlist%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeGeneratedCommandList(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributegeneratedcommandlist%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeOverrunCount(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeoverruncount%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeOverrunCount(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributeoverruncount%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributePacketMulticastRxCount(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketmulticastrxcount%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributePacketMulticastRxCount(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketmulticastrxcount%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributePacketMulticastTxCount(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketmulticasttxcount%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributePacketMulticastTxCount(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketmulticasttxcount%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributePacketUnicastRxCount(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketunicastrxcount%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributePacketUnicastRxCount(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketunicastrxcount%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributePacketUnicastTxCount(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketunicasttxcount%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributePacketUnicastTxCount(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributepacketunicasttxcount%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeRSSI(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributerssi%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeRssi(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributerssi%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeSecurityType(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributesecuritytype%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeSecurityType(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributesecuritytype%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeWiFiVersion(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributewifiversion%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeWiFiVersion(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterwifinetworkdiagnostics/readattributewifiversion%28withclusterstatecache,endpoint,queue,completion%29.md)

## Relationships

### Inherits From
- [MTRGenericBaseCluster](./mtrgenericbasecluster.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterwifinetworkdiagnostics)*