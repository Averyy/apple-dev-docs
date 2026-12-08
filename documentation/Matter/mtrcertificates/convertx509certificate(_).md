# convertX509Certificate(_:)

**Framework**: Matter  
**Kind**: method  
**Role**: Type Method

Convert the given X.509v3 DER encoded certificate to the Matter certificate format.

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
class func convertX509Certificate(_ x509Certificate: Data) -> Data?
```

```objc
+ (MTRCertificateTLVBytes) convertX509Certificate:(MTRCertificateDERBytes) x509Certificate;
```

## Discussion

Returns nil if the conversion fails (e.g. if the input data cannot be parsed as a DER encoded X.509 certificate, or if the certificate cannot be represented in the Matter certificate format).


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcertificates/convertx509certificate(_:))*