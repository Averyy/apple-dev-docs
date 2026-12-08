# convertMatterCertificate(_:)

**Framework**: Matter  
**Kind**: method  
**Role**: Type Method

Convert the given Matter TLV encoded certificate to the X.509v3 DER encoded format.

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
class func convertMatterCertificate(_ matterCertificate: Data) -> Data?
```

```objc
+ (MTRCertificateDERBytes) convertMatterCertificate:(MTRCertificateTLVBytes) matterCertificate;
```

## Discussion

Returns nil if the conversion fails (e.g. if the input data cannot be parsed as a Matter TLV encoded certificate, or if the certificate cannot be represented in the X.509v3 DER format).


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcertificates/convertmattercertificate(_:))*