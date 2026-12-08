# SecQWACTLSBindingError

**Framework**: Security  
**Kind**: enum  
**Role**: Enumeration

Error codes specific to 2-QWAC (qualified website authentication certificate) binding verification.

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
enum SecQWACTLSBindingError
```

```c
enum SecQWACTLSBindingError : CFIndex;
```

## Discussion

Codes in [`kSecQWACTLSBindingErrorDomain`](./ksecqwactlsbindingerrordomain.md) that describe why the system can’t validate or rejects a 2-QWAC TLS certificate binding.

## Topics

### Error codes
- [SecQWACTLSBindingError.certificate](./secqwactlsbindingerror/certificate.md)
  The certificate chain fails to validate.
- [SecQWACTLSBindingError.expired](./secqwactlsbindingerror/expired.md)
  The binding is expired.
- [SecQWACTLSBindingError.malformed](./secqwactlsbindingerror/malformed.md)
  The binding is malformed.
- [SecQWACTLSBindingError.notBound](./secqwactlsbindingerror/notbound.md)
  The binding isn’t bound to the connection’s TLS certificate.
- [SecQWACTLSBindingError.profile](./secqwactlsbindingerror/profile.md)
  A certificate binding profile error.
- [SecQWACTLSBindingError.signature](./secqwactlsbindingerror/signature.md)
  The binding’s signature doesn’t verify.
- [SecQWACTLSBindingError.unavailable](./secqwactlsbindingerror/unavailable.md)
  QWAC validation is unavailable.
### Initializers
- [init?(rawValue: CFIndex)](./secqwactlsbindingerror/init%28rawvalue%29.md)

## Relationships

### Conforms To
- [BitwiseCopyable](../Swift/bitwisecopyable.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [RawRepresentable](../Swift/rawrepresentable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/security/secqwactlsbindingerror)*