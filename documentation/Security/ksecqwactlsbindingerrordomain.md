# kSecQWACTLSBindingErrorDomain

**Framework**: Security  
**Kind**: var  
**Role**: Global Variable

The `CFError` domain for errors that `SecTrustCreateAndVerifyQWACTLSBinding(_:_:_:)` returns.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
let kSecQWACTLSBindingErrorDomain: CFString
```

```c
extern CFStringRef const kSecQWACTLSBindingErrorDomain;
```

## Discussion

Errors in this domain carry a code from [`SecQWACTLSBindingError`](./secqwactlsbindingerror.md). When a failure originates below this layer, the underlying error is available in the user info dictionary under [`kCFErrorUnderlyingErrorKey`](../CoreFoundation/kcferrorunderlyingerrorkey.md). A [`SecQWACTLSBindingError.certificate`](./secqwactlsbindingerror/certificate.md) error carries the trust evaluation’s own error, which identifies the certificate at fault.


---

*[View on Apple Developer](https://developer.apple.com/documentation/security/ksecqwactlsbindingerrordomain)*