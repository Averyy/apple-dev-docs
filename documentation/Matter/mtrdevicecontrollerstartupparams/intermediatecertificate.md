# intermediateCertificate

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Intermediate certificate, in X.509 DER form, to use.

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
var intermediateCertificate: Data? { get set }
```

```objc
@property (nonatomic, copy, nullable) MTRCertificateDERBytes intermediateCertificate;
```

## Discussion

If not nil, rootCertificate must not be nil, and the intermediate certificate must be signed by rootCertificate.

If not nil, and nocSigner is not nil, the public key of this certificate must match the public key of nocSigner.

When creating a new fabric:

- Must not be nil if an intermediate CA is being used.
- Must be nil if an intermediate CA is not being used.

When using an existing fabric:

- If not nil, will be used as the intermediate certificate for issuing operational certificates.
- If nil:

  - If nocSigner is not nil, there is an existing intermediate certificate, and it matches the nocSigner public key, the existing intermediate certificate will be used.
  - Otherwise the fabric will not use an intermediate certificate.  This allows switching from using an intermediate CA to not using one.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams/intermediatecertificate)*