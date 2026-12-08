# SecQWACTLSBindingError.signature

**Framework**: Security  
**Kind**: case  
**Role**: Case

The binding’s signature doesn’t verify.

**Availability**:
- iOS 2.0+
- iPadOS 2.0+
- Mac Catalyst 13.0+
- macOS 10.0+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
case signature
```

```c
kSecQWACTLSBindingErrorSignature
```

## Discussion

This error indicates the JAdES (JSON Advanced Electronic Signatures) signature over the binding doesn’t verify against the public key of the 2-QWAC.


---

*[View on Apple Developer](https://developer.apple.com/documentation/security/secqwactlsbindingerror/signature)*