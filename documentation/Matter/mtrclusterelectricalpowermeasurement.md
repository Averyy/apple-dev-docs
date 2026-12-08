# MTRClusterElectricalPowerMeasurement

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
class MTRClusterElectricalPowerMeasurement
```

```objc
@interface MTRClusterElectricalPowerMeasurement : MTRGenericCluster
```

## Topics

### Initializers
- [init?(device: MTRDevice, endpointID: NSNumber, queue: dispatch_queue_t)](./mtrclusterelectricalpowermeasurement/init%28device,endpointid,queue%29.md)
  The queue is currently unused, but may be used in the future for calling completions for command invocations if commands are added to this cluster.
### Instance Methods
- [func readAttributeAcceptedCommandList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributeacceptedcommandlist%28with%29.md)
- [func readAttributeAccuracy(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributeaccuracy%28with%29.md)
- [func readAttributeActiveCurrent(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributeactivecurrent%28with%29.md)
- [func readAttributeActivePower(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributeactivepower%28with%29.md)
- [func readAttributeApparentCurrent(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributeapparentcurrent%28with%29.md)
- [func readAttributeApparentPower(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributeapparentpower%28with%29.md)
- [func readAttributeAttributeList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributeattributelist%28with%29.md)
- [func readAttributeClusterRevision(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributeclusterrevision%28with%29.md)
- [func readAttributeFeatureMap(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributefeaturemap%28with%29.md)
- [func readAttributeFrequency(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributefrequency%28with%29.md)
- [func readAttributeGeneratedCommandList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributegeneratedcommandlist%28with%29.md)
- [func readAttributeHarmonicCurrents(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributeharmoniccurrents%28with%29.md)
- [func readAttributeHarmonicPhases(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributeharmonicphases%28with%29.md)
- [func readAttributeNeutralCurrent(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributeneutralcurrent%28with%29.md)
- [func readAttributeNumberOfMeasurementTypes(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributenumberofmeasurementtypes%28with%29.md)
- [func readAttributePowerFactor(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributepowerfactor%28with%29.md)
- [func readAttributePowerMode(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributepowermode%28with%29.md)
- [func readAttributeRMSCurrent(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributermscurrent%28with%29.md)
- [func readAttributeRMSPower(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributermspower%28with%29.md)
- [func readAttributeRMSVoltage(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributermsvoltage%28with%29.md)
- [func readAttributeRanges(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributeranges%28with%29.md)
- [func readAttributeReactiveCurrent(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributereactivecurrent%28with%29.md)
- [func readAttributeReactivePower(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributereactivepower%28with%29.md)
- [func readAttributeVoltage(with: MTRReadParams?) -> [String : Any]?](./mtrclusterelectricalpowermeasurement/readattributevoltage%28with%29.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrclusterelectricalpowermeasurement)*