# operationalCertificate

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The operational certificate for the node.  This might be nil if the node is not on a fabric we have access to.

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
var operationalCertificate: Data? { get }
```

```objc
@property (nonatomic, readonly, nullable) MTRCertificateDERBytes operationalCertificate;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrfabricinfo/operationalcertificate)*