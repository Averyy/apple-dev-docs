# rootCertificate

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Root certificate, in X.509 DER form, to use.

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
var rootCertificate: Data? { get set }
```

```objc
@property (nonatomic, copy, nullable) MTRCertificateDERBytes rootCertificate;
```

## Discussion

Must not be nil if an intermediate CA is being used, to allow determination of the root public key.

If not nil, and if an intermediate CA is not being used, the public key of this certificate must match the public key of nocSigner, if nocSigner is not nil.

When creating a new fabric:

- May be nil if nocSigner is not nil and an intermediate CA is not being used.  In that case the nocSigner keypair, which is the keypair for the root certificate, will be used to generate and sign a root certificate, with a random issuer id.  In this case, the fabricID will be included in the root certificate’s subject DN.

When using an existing fabric:

- May be nil if nocSigner is not nil and an intermediate CA is not being used.  In that case, the existing root certificate for the fabric will be used.
- If not nil must satisfy the following properties:

  1. The public key must match the public key of the existing root certificate.
  2. The subject DN must match the subject DN of the existing root certificate.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams/rootcertificate)*