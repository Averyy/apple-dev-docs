# MTRDeviceAttestationInfo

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
class MTRDeviceAttestationInfo
```

```objc
@interface MTRDeviceAttestationInfo : NSObject
```

## Topics

### Initializers
- [init(deviceAttestationChallenge: Data, nonce: Data, elementsTLV: Data, elementsSignature: Data, deviceAttestationCertificate: Data, productAttestationIntermediateCertificate: Data, certificationDeclaration: Data, firmwareInfo: Data)](./mtrdeviceattestationinfo/init%28deviceattestationchallenge,nonce,elementstlv,elementssignature,deviceattestationcertificate,productattestationintermediatecertificate,certificationdeclaration,firmwareinfo%29.md)
### Instance Properties
- [var certificationDeclaration: Data](./mtrdeviceattestationinfo/certificationdeclaration.md)
  The certification declaration of the device.  This is a DER-encoded string representing a CMS-formatted certification declaration.
- [var challenge: Data](./mtrdeviceattestationinfo/challenge.md)
  The attestation challenge from the secure session.
- [var deviceAttestationCertificate: Data](./mtrdeviceattestationinfo/deviceattestationcertificate.md)
  The device attestation certificate for the device.  This can be used to verify signatures created with the device attestation private key.
- [var elementsSignature: Data](./mtrdeviceattestationinfo/elementssignature.md)
- [var elementsTLV: Data](./mtrdeviceattestationinfo/elementstlv.md)
  The TLV-encoded attestation_elements_message that was used to find the certificationDeclaration and firmwareInfo.
- [var firmwareInfo: Data?](./mtrdeviceattestationinfo/firmwareinfo.md)
- [var nonce: Data](./mtrdeviceattestationinfo/nonce.md)
  The attestation nonce from the AttestationRequest command.
- [var productAttestationIntermediateCertificate: Data](./mtrdeviceattestationinfo/productattestationintermediatecertificate.md)
  The product attestation intermediate certificate that can be used to verify the authenticity of the device attestation certificate.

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdeviceattestationinfo)*