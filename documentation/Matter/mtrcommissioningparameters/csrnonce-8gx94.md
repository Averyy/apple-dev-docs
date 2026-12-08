# csrNonce

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The nonce to use when requesting a CSR for the node’s operational certificate.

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
var csrNonce: Data? { get set }
```

```objc
@property (nonatomic, copy, nullable) NSData * csrNonce;
```

## Discussion

If nil, a random nonce will be generated automatically.

If not nil, must be 32 bytes of data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcommissioningparameters/csrnonce-8gx94)*