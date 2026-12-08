# operationalCertificate

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Operational certificate, in X.509 DER form, to use.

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
var operationalCertificate: Data? { get }
```

```objc
@property (nonatomic, copy, readonly, nullable) MTRCertificateDERBytes operationalCertificate;
```

## Discussion

If not nil, will be used as the operational certificate.  In this case operationalKeypair must not be nil.

If nil, an operational certificate will be determined as described in the documentation for nodeID.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams/operationalcertificate)*