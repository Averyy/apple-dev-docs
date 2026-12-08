# attestationNonce

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The nonce to use when requesting attestation information from the device.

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
var attestationNonce: Data? { get set }
```

```objc
@property (nonatomic, copy, nullable) NSData * attestationNonce;
```

## Discussion

If nil, a random nonce will be generated automatically.

If not nil, must be 32 bytes of data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcommissioningparameters/attestationnonce)*