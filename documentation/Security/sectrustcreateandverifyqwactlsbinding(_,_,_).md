# SecTrustCreateAndVerifyQWACTLSBinding(_:_:_:)

**Framework**: Security  
**Kind**: func  
**Role**: Function

Validates a 2-QWAC TLS certificate binding against an established TLS connection, and returns an evaluated trust object for the 2-QWAC.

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
func SecTrustCreateAndVerifyQWACTLSBinding(_ bindingData: CFData, _ tlsTrust: SecTrust, _ error: UnsafeMutablePointer<CFError?>?) -> SecTrust?
```

```c
SecTrustRefSecTrustCreateAndVerifyQWACTLSBinding(CFDataRef bindingData, SecTrustRef tlsTrust, CFErrorRef*error);
```

## Return Value

An evaluated trust object for the 2-QWAC chain taken from the binding’s x5c header parameter. The caller is responsible for calling `CFRelease` on a non-NULL return value when it’s no longer needed. If validating the binding or the 2-QWAC certificate chain fails, returns `NULL`.

## Discussion

This function uses the `bindingData` and `tlsTrust` parameters to validate a 2-QWAC (qualified website authentication certificate) TLS certificate binding against an established TLS connection. On success, it returns an evaluated trust object for the 2-QWAC.

This function verifies the JAdES signature over the binding using the public key of the 2-QWAC. It evaluates the 2-QWAC chain and checks the binding values that ETSI TS 119 411-5 Annex B requires, including that the TLS leaf certificate of `tlsTrust` appears in the signed list of bound certificates. The 2-QWAC is additive: it never affects TLS trust, and success requires both a valid TLS connection and a valid 2-QWAC.

A successful result describes the binding at the time of the call, and is not recorded on either trust object.

This call doesn’t access the network. ETSI TS 119 411-5 Annex B requires the binding to carry the full 2-QWAC chain in its x5c header parameter, up to an issuer on the EU Trusted List, and those issuers are already in the trust store, so the function doesn’t need to fetch anything to build the chain. Network fetching is disabled on the 2-QWAC trust before it’s evaluated: a binding with an incomplete x5c is malformed, and the function rejects it rather than completing it from the network. Evaluation is therefore bounded, and doesn’t follow URLs taken from attacker-supplied certificates.

## Parameters

- `bindingData`: The binding resource fetched from the server, a JWS Compact Serialization carrying a JAdES signature (ETSI TS 119 411-5 Annex B).
- `tlsTrust`: The already-evaluated trust object for the TLS connection the binding claims to bind to. The connection must have passed standard TLS trust evaluation on its own before calling this function.
- `error`: A pointer to a [`CFError`](../CoreFoundation/cferror.md) variable where, on failure, an error object is stored that describes why the function rejects the binding. Binding failures use [`kSecQWACTLSBindingErrorDomain`](./ksecqwactlsbindingerrordomain.md) with a [`SecQWACTLSBindingError`](./secqwactlsbindingerror.md) code; the function reports invalid arguments as [`errSecParam`](./errsecparam.md) in [`kCFErrorDomainOSStatus`](../CoreFoundation/kcferrordomainosstatus.md). The caller is responsible for releasing it.


---

*[View on Apple Developer](https://developer.apple.com/documentation/security/sectrustcreateandverifyqwactlsbinding(_:_:_:))*