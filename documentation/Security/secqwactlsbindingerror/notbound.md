# SecQWACTLSBindingError.notBound

**Framework**: Security  
**Kind**: case  
**Role**: Case

The binding isn’t bound to the connection’s TLS certificate.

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
case notBound
```

```c
kSecQWACTLSBindingErrorNotBound
```

## Discussion

A valid 2-QWAC correctly signs the binding, but the binding doesn’t commit to the TLS certificate of the connection you pass in.


---

*[View on Apple Developer](https://developer.apple.com/documentation/security/secqwactlsbindingerror/notbound)*