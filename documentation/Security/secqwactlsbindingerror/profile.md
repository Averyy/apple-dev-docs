# SecQWACTLSBindingError.profile

**Framework**: Security  
**Kind**: case  
**Role**: Case

A certificate binding profile error.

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
case profile
```

```c
kSecQWACTLSBindingErrorProfile
```

## Discussion

This error indicates the binding parses but doesn’t conform to the Annex B profile. For example, the certificate might have a wrong content type, a signed detached-content descriptor that’s missing or not marked critical, or an unsupported digest algorithm.


---

*[View on Apple Developer](https://developer.apple.com/documentation/security/secqwactlsbindingerror/profile)*