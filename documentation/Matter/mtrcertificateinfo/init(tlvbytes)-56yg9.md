# init(tlvBytes:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Initializes the receiver with an operational certificate in Matter TLV format.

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
init?(tlvBytes bytes: Data)
```

```objc
- (instancetype) initWithTLVBytes:(MTRCertificateTLVBytes) bytes;
```

## Discussion

This can be a node operational certificate, a Matter intermediate certificate, or a Matter root certificate.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcertificateinfo/init(tlvbytes:)-56yg9)*