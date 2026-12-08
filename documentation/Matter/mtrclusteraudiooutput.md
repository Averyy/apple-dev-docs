# MTRClusterAudioOutput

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
class MTRClusterAudioOutput
```

```objc
@interface MTRClusterAudioOutput : MTRGenericCluster
```

## Topics

### Initializers
- [init?(device: MTRDevice, endpoint: UInt16, queue: dispatch_queue_t)](./mtrclusteraudiooutput/init%28device,endpoint,queue%29.md)
- [init?(device: MTRDevice, endpointID: NSNumber, queue: dispatch_queue_t)](./mtrclusteraudiooutput/init%28device,endpointid,queue%29.md)
  For all instance methods that take a completion (i.e. command invocations), the completion will be called on the provided queue.
### Instance Methods
- [func readAttributeAcceptedCommandList(with: MTRReadParams?) -> [String : Any]?](./mtrclusteraudiooutput/readattributeacceptedcommandlist%28with%29.md)
- [func readAttributeAttributeList(with: MTRReadParams?) -> [String : Any]?](./mtrclusteraudiooutput/readattributeattributelist%28with%29.md)
- [func readAttributeClusterRevision(with: MTRReadParams?) -> [String : Any]?](./mtrclusteraudiooutput/readattributeclusterrevision%28with%29.md)
- [func readAttributeCurrentOutput(with: MTRReadParams?) -> [String : Any]?](./mtrclusteraudiooutput/readattributecurrentoutput%28with%29.md)
- [func readAttributeFeatureMap(with: MTRReadParams?) -> [String : Any]?](./mtrclusteraudiooutput/readattributefeaturemap%28with%29.md)
- [func readAttributeGeneratedCommandList(with: MTRReadParams?) -> [String : Any]?](./mtrclusteraudiooutput/readattributegeneratedcommandlist%28with%29.md)
- [func readAttributeOutputList(with: MTRReadParams?) -> [String : Any]?](./mtrclusteraudiooutput/readattributeoutputlist%28with%29.md)
- [func renameOutput(with: MTRAudioOutputClusterRenameOutputParams, expectedValues: [[String : Any]]?, expectedValueInterval: NSNumber?, completion: ((any Error)?) -> Void)](./mtrclusteraudiooutput/renameoutput%28with,expectedvalues,expectedvalueinterval,completion%29.md)
- [func renameOutput(with: MTRAudioOutputClusterRenameOutputParams, expectedValues: [[String : Any]]?, expectedValueInterval: NSNumber?, completionHandler: ((any Error)?) -> Void)](./mtrclusteraudiooutput/renameoutput%28with,expectedvalues,expectedvalueinterval,completionhandler%29.md)
- [func select(with: MTRAudioOutputClusterSelectOutputParams, expectedValues: [[String : Any]]?, expectedValueInterval: NSNumber?, completion: ((any Error)?) -> Void)](./mtrclusteraudiooutput/select%28with,expectedvalues,expectedvalueinterval,completion%29.md)
- [func select(with: MTRAudioOutputClusterSelectOutputParams, expectedValues: [[String : Any]]?, expectedValueInterval: NSNumber?, completionHandler: ((any Error)?) -> Void)](./mtrclusteraudiooutput/select%28with,expectedvalues,expectedvalueinterval,completionhandler%29.md)

## Relationships

### Inherits From
- [MTRGenericCluster](./mtrgenericcluster.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrclusteraudiooutput)*