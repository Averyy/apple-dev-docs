# deviceAttestationCertificate

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The device attestation certificate for the device.  This can be used to verify signatures created with the device attestation private key.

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
var deviceAttestationCertificate: Data { get }
```

```objc
@property (nonatomic, copy, readonly) MTRCertificateDERBytes deviceAttestationCertificate;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdeviceattestationinfo/deviceattestationcertificate)*