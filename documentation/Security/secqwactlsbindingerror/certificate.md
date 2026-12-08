# SecQWACTLSBindingError.certificate

**Framework**: Security  
**Kind**: case  
**Role**: Case

The certificate chain fails to validate.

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
case certificate
```

```c
kSecQWACTLSBindingErrorCertificate
```

## Discussion

The 2-QWAC certificate chain that the binding carries fails to validate, or the trust object’s policy doesn’t specify a hostname. The underlying error describes the trust failure.


---

*[View on Apple Developer](https://developer.apple.com/documentation/security/secqwactlsbindingerror/certificate)*