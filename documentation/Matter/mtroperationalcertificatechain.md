# MTROperationalCertificateChain

**Framework**: Matter  
**Kind**: class  
**Role**: Class

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
class MTROperationalCertificateChain
```

```objc
@interface MTROperationalCertificateChain : NSObject
```

## Topics

### Initializers
- [init(operationalCertificate: Data, intermediateCertificate: Data?, rootCertificate: Data, adminSubject: NSNumber?)](./mtroperationalcertificatechain/init%28operationalcertificate,intermediatecertificate,rootcertificate,adminsubject%29.md)
### Instance Properties
- [var adminSubject: NSNumber?](./mtroperationalcertificatechain/adminsubject.md)
- [var intermediateCertificate: Data?](./mtroperationalcertificatechain/intermediatecertificate.md)
  A nil intermediateCertificate means there is no intermediate.
- [var operationalCertificate: Data](./mtroperationalcertificatechain/operationalcertificate.md)
- [var rootCertificate: Data](./mtroperationalcertificatechain/rootcertificate.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtroperationalcertificatechain)*