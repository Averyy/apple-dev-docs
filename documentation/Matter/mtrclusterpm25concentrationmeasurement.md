# MTRClusterPM25ConcentrationMeasurement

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
class MTRClusterPM25ConcentrationMeasurement
```

```objc
@interface MTRClusterPM25ConcentrationMeasurement : MTRGenericCluster
```

## Topics

### Initializers
- [init?(device: MTRDevice, endpointID: NSNumber, queue: dispatch_queue_t)](./mtrclusterpm25concentrationmeasurement/init%28device,endpointid,queue%29.md)
  The queue is currently unused, but may be used in the future for calling completions for command invocations if commands are added to this cluster.
### Instance Methods
- [func readAttributeAcceptedCommandList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributeacceptedcommandlist%28with%29.md)
- [func readAttributeAttributeList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributeattributelist%28with%29.md)
- [func readAttributeAverageMeasuredValue(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributeaveragemeasuredvalue%28with%29.md)
- [func readAttributeAverageMeasuredValueWindow(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributeaveragemeasuredvaluewindow%28with%29.md)
- [func readAttributeClusterRevision(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributeclusterrevision%28with%29.md)
- [func readAttributeFeatureMap(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributefeaturemap%28with%29.md)
- [func readAttributeGeneratedCommandList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributegeneratedcommandlist%28with%29.md)
- [func readAttributeLevelValue(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributelevelvalue%28with%29.md)
- [func readAttributeMaxMeasuredValue(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributemaxmeasuredvalue%28with%29.md)
- [func readAttributeMeasuredValue(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributemeasuredvalue%28with%29.md)
- [func readAttributeMeasurementMedium(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributemeasurementmedium%28with%29.md)
- [func readAttributeMeasurementUnit(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributemeasurementunit%28with%29.md)
- [func readAttributeMinMeasuredValue(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributeminmeasuredvalue%28with%29.md)
- [func readAttributePeakMeasuredValue(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributepeakmeasuredvalue%28with%29.md)
- [func readAttributePeakMeasuredValueWindow(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributepeakmeasuredvaluewindow%28with%29.md)
- [func readAttributeUncertainty(with: MTRReadParams?) -> [String : Any]?](./mtrclusterpm25concentrationmeasurement/readattributeuncertainty%28with%29.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrclusterpm25concentrationmeasurement)*