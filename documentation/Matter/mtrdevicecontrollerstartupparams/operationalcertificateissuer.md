# operationalCertificateIssuer

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The certificate issuer delegate to use for issuing operational certificates when commissioning devices.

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
var operationalCertificateIssuer: (any MTROperationalCertificateIssuer)? { get set }
```

```objc
@property (nonatomic, strong, nullable) id<MTROperationalCertificateIssuer> operationalCertificateIssuer;
```

## Discussion

The value can be `nil` if this controller either does not issue operational certificates at all or internally generates the certificates that it issues. In the latter case, `nocSigner` must not be `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams/operationalcertificateissuer)*