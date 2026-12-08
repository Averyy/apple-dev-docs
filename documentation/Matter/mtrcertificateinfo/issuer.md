# issuer

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The Distinguished Name of the issuer of the certificate.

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
var issuer: MTRDistinguishedNameInfo { get }
```

```objc
@property (retain, readonly) MTRDistinguishedNameInfo * issuer;
```

## Discussion

For a node operational certificate, the issuer will match the subject of the root certificate or intermediate certificate that represents the entity that issued the node operational certificate.

For an intermediate certificate, the issuer will match the subject of the root certificate.

Matter root certificates are self-signed, i.e. the issuer and the subject are the same.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcertificateinfo/issuer)*