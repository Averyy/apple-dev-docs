# MTRFabricInfo

**Framework**: Matter  
**Kind**: class  
**Role**: Class

**Availability**:
- iOS 16.5+
- iPadOS 16.5+
- Mac Catalyst 16.5+
- macOS 13.4+
- tvOS 16.5+
- visionOS 1.0+
- watchOS 9.5+

## Declaration

```swift
class MTRFabricInfo
```

```objc
@interface MTRFabricInfo : NSObject
```

## Topics

### Instance Properties
- [var fabricID: NSNumber](./mtrfabricinfo/fabricid.md)
  Fabric identifier (scoped to the root public key) for the fabric.
- [var fabricIndex: NSNumber](./mtrfabricinfo/fabricindex.md)
  The fabric index which identifies the fabric on the node.
- [var intermediateCertificate: Data?](./mtrfabricinfo/intermediatecertificate.md)
- [var intermediateCertificateTLV: Data?](./mtrfabricinfo/intermediatecertificatetlv.md)
  The same intermediate certificate as intermediateCertificate, in Matter TLV format.
- [var label: String](./mtrfabricinfo/label.md)
  The string label for the fabric.  May be empty.
- [var nodeID: NSNumber](./mtrfabricinfo/nodeid.md)
  Node identifier for the given node on the fabric.
- [var operationalCertificate: Data?](./mtrfabricinfo/operationalcertificate.md)
  The operational certificate for the node.  This might be nil if the node is not on a fabric we have access to.
- [var operationalCertificateTLV: Data?](./mtrfabricinfo/operationalcertificatetlv.md)
  The same operational certificate as operationalCertificate, in Matter TLV format.
- [var rootCertificate: Data?](./mtrfabricinfo/rootcertificate.md)
- [var rootCertificateTLV: Data?](./mtrfabricinfo/rootcertificatetlv.md)
  The same root certificate as rootCertificate, in Matter TLV format.
- [var rootPublicKey: Data](./mtrfabricinfo/rootpublickey.md)
  Root public key for the fabric.
- [var vendorID: NSNumber](./mtrfabricinfo/vendorid.md)
  Vendor identifier for the fabric.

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrfabricinfo)*