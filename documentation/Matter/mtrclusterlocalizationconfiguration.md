# MTRClusterLocalizationConfiguration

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
class MTRClusterLocalizationConfiguration
```

```objc
@interface MTRClusterLocalizationConfiguration : MTRGenericCluster
```

## Topics

### Initializers
- [init?(device: MTRDevice, endpoint: UInt16, queue: dispatch_queue_t)](./mtrclusterlocalizationconfiguration/init%28device,endpoint,queue%29.md)
- [init?(device: MTRDevice, endpointID: NSNumber, queue: dispatch_queue_t)](./mtrclusterlocalizationconfiguration/init%28device,endpointid,queue%29.md)
  The queue is currently unused, but may be used in the future for calling completions for command invocations if commands are added to this cluster.
### Instance Methods
- [func readAttributeAcceptedCommandList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterlocalizationconfiguration/readattributeacceptedcommandlist%28with%29.md)
- [func readAttributeActiveLocale(with: MTRReadParams?) -> [String : Any]?](./mtrclusterlocalizationconfiguration/readattributeactivelocale%28with%29.md)
- [func readAttributeAttributeList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterlocalizationconfiguration/readattributeattributelist%28with%29.md)
- [func readAttributeClusterRevision(with: MTRReadParams?) -> [String : Any]?](./mtrclusterlocalizationconfiguration/readattributeclusterrevision%28with%29.md)
- [func readAttributeFeatureMap(with: MTRReadParams?) -> [String : Any]?](./mtrclusterlocalizationconfiguration/readattributefeaturemap%28with%29.md)
- [func readAttributeGeneratedCommandList(with: MTRReadParams?) -> [String : Any]?](./mtrclusterlocalizationconfiguration/readattributegeneratedcommandlist%28with%29.md)
- [func readAttributeSupportedLocales(with: MTRReadParams?) -> [String : Any]?](./mtrclusterlocalizationconfiguration/readattributesupportedlocales%28with%29.md)
- [func writeAttributeActiveLocale(withValue: [String : Any], expectedValueInterval: NSNumber)](./mtrclusterlocalizationconfiguration/writeattributeactivelocale%28withvalue,expectedvalueinterval%29.md)
- [func writeAttributeActiveLocale(withValue: [String : Any], expectedValueInterval: NSNumber, params: MTRWriteParams?)](./mtrclusterlocalizationconfiguration/writeattributeactivelocale%28withvalue,expectedvalueinterval,params%29.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrclusterlocalizationconfiguration)*