# MTRBaseClusterLevelControl

**Framework**: Matter  
**Kind**: class  
**Role**: Class

An interface for controlling devices with a settable level between fully on and fully off.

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
class MTRBaseClusterLevelControl
```

```objc
@interface MTRBaseClusterLevelControl : MTRGenericBaseCluster
```

## Overview

Use this class to read and write the attributes of this cluster and send its commands to one endpoint of a node. Create an instance with [`init(device:endpointID:queue:)`](./mtrbaseclusterlevelcontrol/init%28device,endpointid,queue%29.md), passing the [`MTRBaseDevice`](./mtrbasedevice.md) that represents the node, the ID of the endpoint, and the queue on which the framework calls your completion handlers.

## Topics

### Initializers
- [init?(device: MTRBaseDevice, endpoint: UInt16, queue: dispatch_queue_t)](./mtrbaseclusterlevelcontrol/init%28device,endpoint,queue%29.md)
- [init?(device: MTRBaseDevice, endpointID: NSNumber, queue: dispatch_queue_t)](./mtrbaseclusterlevelcontrol/init%28device,endpointid,queue%29.md)
  For all instance methods (reads, writes, commands) that take a completion, the completion will be called on the provided queue.
### Instance Methods
- [func move(with: MTRLevelControlClusterMoveParams, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/move%28with,completion%29.md)
  Changes the level of the device continuously.
- [func move(with: MTRLevelControlClusterMoveParams, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/move%28with,completionhandler%29.md)
- [func moveToClosestFrequency(with: MTRLevelControlClusterMoveToClosestFrequencyParams, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/movetoclosestfrequency%28with,completion%29.md)
  Sets the frequency of the device.
- [func moveToClosestFrequency(with: MTRLevelControlClusterMoveToClosestFrequencyParams, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/movetoclosestfrequency%28with,completionhandler%29.md)
- [func moveToLevel(with: MTRLevelControlClusterMoveToLevelParams, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/movetolevel%28with,completion%29.md)
  Sets the level of the device.
- [func moveToLevel(with: MTRLevelControlClusterMoveToLevelParams, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/movetolevel%28with,completionhandler%29.md)
- [func moveToLevelWithOnOff(with: MTRLevelControlClusterMoveToLevelWithOnOffParams, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/movetolevelwithonoff%28with,completion%29.md)
  Sets the level of the device, and may turn it on or off.
- [func moveToLevelWithOnOff(with: MTRLevelControlClusterMoveToLevelWithOnOffParams, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/movetolevelwithonoff%28with,completionhandler%29.md)
- [func moveWithOnOff(with: MTRLevelControlClusterMoveWithOnOffParams, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/movewithonoff%28with,completion%29.md)
  Changes the level of the device continuously, and may turn it on or off.
- [func moveWithOnOff(with: MTRLevelControlClusterMoveWithOnOffParams, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/movewithonoff%28with,completionhandler%29.md)
- [func readAttributeAcceptedCommandList(completion: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeacceptedcommandlist%28completion%29.md)
- [func readAttributeAcceptedCommandList(completionHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeacceptedcommandlist%28completionhandler%29.md)
- [func readAttributeAttributeList(completion: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeattributelist%28completion%29.md)
- [func readAttributeAttributeList(completionHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeattributelist%28completionhandler%29.md)
- [func readAttributeClusterRevision(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeclusterrevision%28completion%29.md)
- [func readAttributeClusterRevision(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeclusterrevision%28completionhandler%29.md)
- [func readAttributeCurrentFrequency(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributecurrentfrequency%28completion%29.md)
- [func readAttributeCurrentFrequency(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributecurrentfrequency%28completionhandler%29.md)
- [func readAttributeCurrentLevel(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributecurrentlevel%28completion%29.md)
- [func readAttributeCurrentLevel(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributecurrentlevel%28completionhandler%29.md)
- [func readAttributeDefaultMoveRate(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributedefaultmoverate%28completion%29.md)
- [func readAttributeDefaultMoveRate(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributedefaultmoverate%28completionhandler%29.md)
- [func readAttributeFeatureMap(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributefeaturemap%28completion%29.md)
- [func readAttributeFeatureMap(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributefeaturemap%28completionhandler%29.md)
- [func readAttributeGeneratedCommandList(completion: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributegeneratedcommandlist%28completion%29.md)
- [func readAttributeGeneratedCommandList(completionHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributegeneratedcommandlist%28completionhandler%29.md)
- [func readAttributeMaxFrequency(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributemaxfrequency%28completion%29.md)
- [func readAttributeMaxFrequency(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributemaxfrequency%28completionhandler%29.md)
- [func readAttributeMaxLevel(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributemaxlevel%28completion%29.md)
- [func readAttributeMaxLevel(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributemaxlevel%28completionhandler%29.md)
- [func readAttributeMinFrequency(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeminfrequency%28completion%29.md)
- [func readAttributeMinFrequency(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeminfrequency%28completionhandler%29.md)
- [func readAttributeMinLevel(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeminlevel%28completion%29.md)
- [func readAttributeMinLevel(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeminlevel%28completionhandler%29.md)
- [func readAttributeOffTransitionTime(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeofftransitiontime%28completion%29.md)
- [func readAttributeOffTransitionTime(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeofftransitiontime%28completionhandler%29.md)
- [func readAttributeOnLevel(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeonlevel%28completion%29.md)
- [func readAttributeOnLevel(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeonlevel%28completionhandler%29.md)
- [func readAttributeOnOffTransitionTime(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeonofftransitiontime%28completion%29.md)
- [func readAttributeOnOffTransitionTime(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeonofftransitiontime%28completionhandler%29.md)
- [func readAttributeOnTransitionTime(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeontransitiontime%28completion%29.md)
- [func readAttributeOnTransitionTime(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeontransitiontime%28completionhandler%29.md)
- [func readAttributeOptions(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeoptions%28completion%29.md)
- [func readAttributeOptions(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeoptions%28completionhandler%29.md)
- [func readAttributeRemainingTime(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeremainingtime%28completion%29.md)
- [func readAttributeRemainingTime(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeremainingtime%28completionhandler%29.md)
- [func readAttributeStartUpCurrentLevel(completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributestartupcurrentlevel%28completion%29.md)
- [func readAttributeStartUpCurrentLevel(completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributestartupcurrentlevel%28completionhandler%29.md)
- [func step(with: MTRLevelControlClusterStepParams, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/step%28with,completion%29.md)
  Adjusts the level of the device.
- [func step(with: MTRLevelControlClusterStepParams, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/step%28with,completionhandler%29.md)
- [func stepWithOnOff(with: MTRLevelControlClusterStepWithOnOffParams, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/stepwithonoff%28with,completion%29.md)
  Adjusts the level of the device, and may turn it on or off.
- [func stepWithOnOff(with: MTRLevelControlClusterStepWithOnOffParams, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/stepwithonoff%28with,completionhandler%29.md)
- [func stop(with: MTRLevelControlClusterStopParams, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/stop%28with,completion%29.md)
  Stops an ongoing level change.
- [func stop(with: MTRLevelControlClusterStopParams, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/stop%28with,completionhandler%29.md)
- [func stopWithOnOff(with: MTRLevelControlClusterStopWithOnOffParams, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/stopwithonoff%28with,completion%29.md)
  Stops an ongoing level change on a device that also turns on and off.
- [func stopWithOnOff(with: MTRLevelControlClusterStopWithOnOffParams, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/stopwithonoff%28with,completionhandler%29.md)
- [func subscribeAttributeAcceptedCommandList(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeacceptedcommandlist%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeAcceptedCommandList(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeacceptedcommandlist%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeAttributeList(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeattributelist%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeAttributeList(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeattributelist%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeClusterRevision(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeclusterrevision%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeClusterRevision(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeclusterrevision%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeCurrentFrequency(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributecurrentfrequency%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeCurrentFrequency(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributecurrentfrequency%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeCurrentLevel(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributecurrentlevel%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeCurrentLevel(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributecurrentlevel%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeDefaultMoveRate(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributedefaultmoverate%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeDefaultMoveRate(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributedefaultmoverate%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeFeatureMap(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributefeaturemap%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeFeatureMap(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributefeaturemap%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeGeneratedCommandList(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributegeneratedcommandlist%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeGeneratedCommandList(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributegeneratedcommandlist%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeMaxFrequency(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributemaxfrequency%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeMaxFrequency(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributemaxfrequency%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeMaxLevel(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributemaxlevel%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeMaxLevel(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributemaxlevel%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeMinFrequency(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeminfrequency%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeMinFrequency(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeminfrequency%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeMinLevel(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeminlevel%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeMinLevel(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeminlevel%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeOffTransitionTime(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeofftransitiontime%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeOffTransitionTime(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeofftransitiontime%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeOnLevel(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeonlevel%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeOnLevel(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeonlevel%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeOnOffTransitionTime(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeonofftransitiontime%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeOnOffTransitionTime(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeonofftransitiontime%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeOnTransitionTime(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeontransitiontime%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeOnTransitionTime(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeontransitiontime%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeOptions(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeoptions%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeOptions(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeoptions%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeRemainingTime(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeremainingtime%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeRemainingTime(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributeremainingtime%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeStartUpCurrentLevel(with: MTRSubscribeParams, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributestartupcurrentlevel%28with,subscriptionestablished,reporthandler%29.md)
- [func subscribeAttributeStartUpCurrentLevel(withMinInterval: NSNumber, maxInterval: NSNumber, params: MTRSubscribeParams?, subscriptionEstablished: MTRSubscriptionEstablishedHandler?, reportHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/subscribeattributestartupcurrentlevel%28withmininterval,maxinterval,params,subscriptionestablished,reporthandler%29.md)
- [func writeAttributeDefaultMoveRate(withValue: NSNumber?, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributedefaultmoverate%28withvalue,completion%29.md)
- [func writeAttributeDefaultMoveRate(withValue: NSNumber?, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributedefaultmoverate%28withvalue,completionhandler%29.md)
- [func writeAttributeDefaultMoveRate(withValue: NSNumber?, params: MTRWriteParams?, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributedefaultmoverate%28withvalue,params,completion%29.md)
- [func writeAttributeDefaultMoveRate(withValue: NSNumber?, params: MTRWriteParams?, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributedefaultmoverate%28withvalue,params,completionhandler%29.md)
- [func writeAttributeOffTransitionTime(withValue: NSNumber?, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeofftransitiontime%28withvalue,completion%29.md)
- [func writeAttributeOffTransitionTime(withValue: NSNumber?, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeofftransitiontime%28withvalue,completionhandler%29.md)
- [func writeAttributeOffTransitionTime(withValue: NSNumber?, params: MTRWriteParams?, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeofftransitiontime%28withvalue,params,completion%29.md)
- [func writeAttributeOffTransitionTime(withValue: NSNumber?, params: MTRWriteParams?, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeofftransitiontime%28withvalue,params,completionhandler%29.md)
- [func writeAttributeOnLevel(withValue: NSNumber?, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeonlevel%28withvalue,completion%29.md)
- [func writeAttributeOnLevel(withValue: NSNumber?, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeonlevel%28withvalue,completionhandler%29.md)
- [func writeAttributeOnLevel(withValue: NSNumber?, params: MTRWriteParams?, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeonlevel%28withvalue,params,completion%29.md)
- [func writeAttributeOnLevel(withValue: NSNumber?, params: MTRWriteParams?, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeonlevel%28withvalue,params,completionhandler%29.md)
- [func writeAttributeOnOffTransitionTime(withValue: NSNumber, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeonofftransitiontime%28withvalue,completion%29.md)
- [func writeAttributeOnOffTransitionTime(withValue: NSNumber, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeonofftransitiontime%28withvalue,completionhandler%29.md)
- [func writeAttributeOnOffTransitionTime(withValue: NSNumber, params: MTRWriteParams?, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeonofftransitiontime%28withvalue,params,completion%29.md)
- [func writeAttributeOnOffTransitionTime(withValue: NSNumber, params: MTRWriteParams?, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeonofftransitiontime%28withvalue,params,completionhandler%29.md)
- [func writeAttributeOnTransitionTime(withValue: NSNumber?, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeontransitiontime%28withvalue,completion%29.md)
- [func writeAttributeOnTransitionTime(withValue: NSNumber?, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeontransitiontime%28withvalue,completionhandler%29.md)
- [func writeAttributeOnTransitionTime(withValue: NSNumber?, params: MTRWriteParams?, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeontransitiontime%28withvalue,params,completion%29.md)
- [func writeAttributeOnTransitionTime(withValue: NSNumber?, params: MTRWriteParams?, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeontransitiontime%28withvalue,params,completionhandler%29.md)
- [func writeAttributeOptions(withValue: NSNumber, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeoptions%28withvalue,completion%29.md)
- [func writeAttributeOptions(withValue: NSNumber, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeoptions%28withvalue,completionhandler%29.md)
- [func writeAttributeOptions(withValue: NSNumber, params: MTRWriteParams?, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeoptions%28withvalue,params,completion%29.md)
- [func writeAttributeOptions(withValue: NSNumber, params: MTRWriteParams?, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributeoptions%28withvalue,params,completionhandler%29.md)
- [func writeAttributeStartUpCurrentLevel(withValue: NSNumber?, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributestartupcurrentlevel%28withvalue,completion%29.md)
- [func writeAttributeStartUpCurrentLevel(withValue: NSNumber?, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributestartupcurrentlevel%28withvalue,completionhandler%29.md)
- [func writeAttributeStartUpCurrentLevel(withValue: NSNumber?, params: MTRWriteParams?, completion: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributestartupcurrentlevel%28withvalue,params,completion%29.md)
- [func writeAttributeStartUpCurrentLevel(withValue: NSNumber?, params: MTRWriteParams?, completionHandler: ((any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/writeattributestartupcurrentlevel%28withvalue,params,completionhandler%29.md)
### Type Methods
- [class func readAttributeAcceptedCommandList(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeacceptedcommandlist%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeAcceptedCommandList(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeacceptedcommandlist%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeAttributeList(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeattributelist%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeAttributeList(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeattributelist%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeClusterRevision(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeclusterrevision%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeClusterRevision(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeclusterrevision%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeCurrentFrequency(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributecurrentfrequency%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeCurrentFrequency(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributecurrentfrequency%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeCurrentLevel(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributecurrentlevel%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeCurrentLevel(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributecurrentlevel%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeDefaultMoveRate(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributedefaultmoverate%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeDefaultMoveRate(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributedefaultmoverate%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeFeatureMap(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributefeaturemap%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeFeatureMap(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributefeaturemap%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeGeneratedCommandList(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributegeneratedcommandlist%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeGeneratedCommandList(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: ([Any]?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributegeneratedcommandlist%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeMaxFrequency(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributemaxfrequency%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeMaxFrequency(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributemaxfrequency%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeMaxLevel(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributemaxlevel%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeMaxLevel(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributemaxlevel%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeMinFrequency(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeminfrequency%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeMinFrequency(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeminfrequency%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeMinLevel(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeminlevel%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeMinLevel(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeminlevel%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeOffTransitionTime(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeofftransitiontime%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeOffTransitionTime(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeofftransitiontime%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeOnLevel(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeonlevel%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeOnLevel(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeonlevel%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeOnOffTransitionTime(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeonofftransitiontime%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeOnOffTransitionTime(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeonofftransitiontime%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeOnTransitionTime(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeontransitiontime%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeOnTransitionTime(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeontransitiontime%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeOptions(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeoptions%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeOptions(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeoptions%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeRemainingTime(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeremainingtime%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeRemainingTime(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributeremainingtime%28withclusterstatecache,endpoint,queue,completion%29.md)
- [class func readAttributeStartUpCurrentLevel(withAttributeCache: MTRAttributeCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completionHandler: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributestartupcurrentlevel%28withattributecache,endpoint,queue,completionhandler%29.md)
- [class func readAttributeStartUpCurrentLevel(withClusterStateCache: MTRClusterStateCacheContainer, endpoint: NSNumber, queue: dispatch_queue_t, completion: (NSNumber?, (any Error)?) -> Void)](./mtrbaseclusterlevelcontrol/readattributestartupcurrentlevel%28withclusterstatecache,endpoint,queue,completion%29.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbaseclusterlevelcontrol)*