# operationalCertificateIssuerQueue

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The dispatch queue on which operationalCertificateIssuer should be called. Allowed to be nil if and only if operationalCertificateIssuer is nil.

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
var operationalCertificateIssuerQueue: dispatch_queue_t? { get set }
```

```objc
@property (nonatomic, strong, nullable) dispatch_queue_t operationalCertificateIssuerQueue;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams/operationalcertificateissuerqueue)*