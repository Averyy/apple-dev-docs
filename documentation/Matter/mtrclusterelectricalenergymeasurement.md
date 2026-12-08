# MTRClusterElectricalEnergyMeasurement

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
class MTRClusterElectricalEnergyMeasurement
```

```objc
@interface MTRClusterElectricalEnergyMeasurement : MTRGenericCluster
```

## Topics

### Initializers
- [init?(device: MTRDevice, endpointID: NSNumber, queue: dispatch_queue_t)](./mtrclusterelectricalenergymeasurement/init%28device,endpointid,queue%29.md)
  The queue is currently unused, but may be used in the future for calling completions for command invocations if commands are added to this cluster.
### Instance Methods
- [func readAttributeAcceptedCommandList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalenergymeasurement/readattributeacceptedcommandlist%28with%29.md)
- [func readAttributeAccuracy(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalenergymeasurement/readattributeaccuracy%28with%29.md)
- [func readAttributeAttributeList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalenergymeasurement/readattributeattributelist%28with%29.md)
- [func readAttributeClusterRevision(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalenergymeasurement/readattributeclusterrevision%28with%29.md)
- [func readAttributeCumulativeEnergyExported(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalenergymeasurement/readattributecumulativeenergyexported%28with%29.md)
- [func readAttributeCumulativeEnergyImported(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalenergymeasurement/readattributecumulativeenergyimported%28with%29.md)
- [func readAttributeCumulativeEnergyReset(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalenergymeasurement/readattributecumulativeenergyreset%28with%29.md)
- [func readAttributeFeatureMap(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalenergymeasurement/readattributefeaturemap%28with%29.md)
- [func readAttributeGeneratedCommandList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalenergymeasurement/readattributegeneratedcommandlist%28with%29.md)
- [func readAttributePeriodicEnergyExported(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalenergymeasurement/readattributeperiodicenergyexported%28with%29.md)
- [func readAttributePeriodicEnergyImported(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalenergymeasurement/readattributeperiodicenergyimported%28with%29.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrclusterelectricalenergymeasurement)*