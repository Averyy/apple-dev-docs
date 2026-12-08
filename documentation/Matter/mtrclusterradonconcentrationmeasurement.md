# MTRClusterRadonConcentrationMeasurement

**Framework**: Matter  
**Kind**: class  
**Role**: Class

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
class MTRClusterRadonConcentrationMeasurement
```

```objc
@interface MTRClusterRadonConcentrationMeasurement : MTRGenericCluster
```

## Topics

### Initializers
- [init?(device: MTRDevice, endpointID: NSNumber, queue: dispatch_queue_t)](./mtrclusterradonconcentrationmeasurement/init%28device,endpointid,queue%29.md)
  The queue is currently unused, but may be used in the future for calling completions for command invocations if commands are added to this cluster.
### Instance Methods
- [func readAttributeAcceptedCommandList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributeacceptedcommandlist%28with%29.md)
- [func readAttributeAttributeList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributeattributelist%28with%29.md)
- [func readAttributeAverageMeasuredValue(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributeaveragemeasuredvalue%28with%29.md)
- [func readAttributeAverageMeasuredValueWindow(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributeaveragemeasuredvaluewindow%28with%29.md)
- [func readAttributeClusterRevision(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributeclusterrevision%28with%29.md)
- [func readAttributeFeatureMap(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributefeaturemap%28with%29.md)
- [func readAttributeGeneratedCommandList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributegeneratedcommandlist%28with%29.md)
- [func readAttributeLevelValue(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributelevelvalue%28with%29.md)
- [func readAttributeMaxMeasuredValue(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributemaxmeasuredvalue%28with%29.md)
- [func readAttributeMeasuredValue(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributemeasuredvalue%28with%29.md)
- [func readAttributeMeasurementMedium(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributemeasurementmedium%28with%29.md)
- [func readAttributeMeasurementUnit(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributemeasurementunit%28with%29.md)
- [func readAttributeMinMeasuredValue(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributeminmeasuredvalue%28with%29.md)
- [func readAttributePeakMeasuredValue(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributepeakmeasuredvalue%28with%29.md)
- [func readAttributePeakMeasuredValueWindow(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributepeakmeasuredvaluewindow%28with%29.md)
- [func readAttributeUncertainty(with: MTRReadParams?) -> [String : Any]?](./mtrclusterradonconcentrationmeasurement/readattributeuncertainty%28with%29.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrclusterradonconcentrationmeasurement)*