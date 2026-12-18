# init(ipk:operationalKeypair:operationalCertificate:intermediateCertificate:rootCertificate:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Creates parameters for a controller that has no local certificate-signing keys.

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
init(ipk: Data, operationalKeypair: any MTRKeypair, operationalCertificate: Data, intermediateCertificate: Data?, rootCertificate: Data)
```

```objc
- (instancetype) initWithIPK:(NSData *) ipk operationalKeypair:(id<MTRKeypair>) operationalKeypair operationalCertificate:(MTRCertificateDERBytes) operationalCertificate intermediateCertificate:(MTRCertificateDERBytes) intermediateCertificate rootCertificate:(MTRCertificateDERBytes) rootCertificate;
```

## Discussion

Creates startup parameters for a controller that cannot sign operational certificates itself and therefore needs a complete operational certificate chain. Use this initialization method when none of the certificate-signing private keys is available locally.

A controller created from `MTRDeviceControllerStartupParams` initialized with this method cannot commission devices unless you set `operationalCertificateIssuer` and `operationalCertificateIssuerQueue`.

The controller derives its fabric ID and node ID from `operationalCertificate`.

## Parameters

- `ipk`: The identity protection key. It must be 16 bytes in length.
- `operationalKeypair`: The keypair for the controller’s operational certificate.
- `operationalCertificate`: The controller’s operational certificate.
- `intermediateCertificate`: The certificate that signed `operationalCertificate`, or `nil` if `rootCertificate` signs `operationalCertificate` directly.
- `rootCertificate`: The root certificate of the operational certificate chain.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams/init(ipk:operationalkeypair:operationalcertificate:intermediatecertificate:rootcertificate:)-3l4qp)*