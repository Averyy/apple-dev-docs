# MTROperationalCertificateIssuer

**Framework**: Matter  
**Kind**: protocol  
**Role**: Protocol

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
protocol MTROperationalCertificateIssuer
```

```objc
@protocol MTROperationalCertificateIssuer
```

## Mentions

- [Onboarding a Matter device](./onboarding-a-matter-device.md)

## Topics

### Instance Properties
- [var shouldSkipAttestationCertificateValidation: Bool](./mtroperationalcertificateissuer/shouldskipattestationcertificatevalidation.md)
### Instance Methods
- [func issueOperationalCertificate(forRequest: MTROperationalCSRInfo, attestationInfo: MTRDeviceAttestationInfo, controller: MTRDeviceController, completion: (MTROperationalCertificateChain?, (any Error)?) -> Void)](./mtroperationalcertificateissuer/issueoperationalcertificate%28forrequest,attestationinfo,controller,completion%29.md)
  Issues an operational certificate for the device that the controller is commissioning.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtroperationalcertificateissuer)*