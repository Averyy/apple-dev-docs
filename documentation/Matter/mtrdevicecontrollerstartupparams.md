# MTRDeviceControllerStartupParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

Parameters that start a device controller with either a certificate-signing keypair or an existing operational certificate chain.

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
class MTRDeviceControllerStartupParams
```

```objc
@interface MTRDeviceControllerStartupParams : NSObject
```

## Mentions

- [Onboarding a Matter device](./onboarding-a-matter-device.md)

## Topics

### Initializers
- [init(ipk: Data, fabricID: NSNumber, nocSigner: any MTRKeypair)](./mtrdevicecontrollerstartupparams/init%28ipk,fabricid,nocsigner%29-810ix.md)
  Creates startup parameters for a controller that signs operational certificates with the specified keypair.
- [init(ipk: Data, operationalKeypair: any MTRKeypair, operationalCertificate: Data, intermediateCertificate: Data?, rootCertificate: Data)](./mtrdevicecontrollerstartupparams/init%28ipk,operationalkeypair,operationalcertificate,intermediatecertificate,rootcertificate%29-3l4qp.md)
  Creates parameters for a controller that has no local certificate-signing keys.
- [init(operationalKeypair: any MTRKeypair, operationalCertificate: Data, intermediateCertificate: Data?, rootCertificate: Data, ipk: Data)](./mtrdevicecontrollerstartupparams/init%28operationalkeypair,operationalcertificate,intermediatecertificate,rootcertificate,ipk%29.md)
- [init(signingKeypair: any MTRKeypair, fabricId: UInt64, ipk: Data)](./mtrdevicecontrollerstartupparams/init%28signingkeypair,fabricid,ipk%29.md)
- [init(IPK: Data, fabricID: NSNumber, nocSigner: any MTRKeypair)](./mtrdevicecontrollerstartupparams/init%28ipk,fabricid,nocsigner%29-6tfo5.md)
- [init(IPK: Data, operationalKeypair: any MTRKeypair, operationalCertificate: Data, intermediateCertificate: Data?, rootCertificate: Data)](./mtrdevicecontrollerstartupparams/init%28ipk,operationalkeypair,operationalcertificate,intermediatecertificate,rootcertificate%29-3k8x7.md)
- [init(signing: any MTRKeypair, fabricId: UInt64, ipk: Data)](./mtrdevicecontrollerstartupparams/init%28signing,fabricid,ipk%29.md)
### Instance Properties
- [var caseAuthenticatedTags: Set<NSNumber>?](./mtrdevicecontrollerstartupparams/caseauthenticatedtags.md)
  CASE authenticated tags to use for this controller’s operational certificate.
- [var fabricID: NSNumber](./mtrdevicecontrollerstartupparams/fabricid-1cm6z.md)
  Fabric id for the controller.  Must be set to a nonzero value.  This is scoped by the root public key, which is determined as follows:
- [var fabricId: UInt64](./mtrdevicecontrollerstartupparams/fabricid-1cm7v.md)
- [var intermediateCertificate: Data?](./mtrdevicecontrollerstartupparams/intermediatecertificate.md)
  Intermediate certificate, in X.509 DER form, to use.
- [var ipk: Data](./mtrdevicecontrollerstartupparams/ipk.md)
  The identity protection key (IPK) to use for the controller’s fabric.
- [var nocSigner: (any MTRKeypair)?](./mtrdevicecontrollerstartupparams/nocsigner.md)
  Keypair used to sign operational certificates.  This is the root CA keypair if not using an intermediate CA, the intermediate CA’s keypair otherwise.
- [var nodeID: NSNumber?](./mtrdevicecontrollerstartupparams/nodeid-9iwwv.md)
  Node id for this controller.
- [var nodeId: NSNumber?](./mtrdevicecontrollerstartupparams/nodeid-9iwxr.md)
- [var operationalCertificate: Data?](./mtrdevicecontrollerstartupparams/operationalcertificate.md)
  Operational certificate, in X.509 DER form, to use.
- [var operationalCertificateIssuer: (any MTROperationalCertificateIssuer)?](./mtrdevicecontrollerstartupparams/operationalcertificateissuer.md)
  The certificate issuer delegate to use for issuing operational certificates when commissioning devices.
- [var operationalCertificateIssuerQueue: dispatch_queue_t?](./mtrdevicecontrollerstartupparams/operationalcertificateissuerqueue.md)
  The dispatch queue on which operationalCertificateIssuer should be called. Allowed to be nil if and only if operationalCertificateIssuer is nil.
- [var operationalKeypair: (any MTRKeypair)?](./mtrdevicecontrollerstartupparams/operationalkeypair.md)
  Operational keypair to use.  If operationalCertificate is not nil, the public key must match operationalCertificate.
- [var rootCertificate: Data?](./mtrdevicecontrollerstartupparams/rootcertificate.md)
  Root certificate, in X.509 DER form, to use.
- [var vendorID: NSNumber?](./mtrdevicecontrollerstartupparams/vendorid-8ru1s.md)
  Vendor ID (allocated by the Connectivity Standards Alliance) for this controller.
- [var vendorId: NSNumber?](./mtrdevicecontrollerstartupparams/vendorid-8ru0w.md)
### Default Implementations
- [MTRDeviceControllerStartupParams Implementations](./mtrdevicecontrollerstartupparams/mtrdevicecontrollerstartupparams-implementations.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams)*