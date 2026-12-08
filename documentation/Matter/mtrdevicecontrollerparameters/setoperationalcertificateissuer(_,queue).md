# setOperationalCertificateIssuer(_:queue:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Set an MTROperationalCertificateIssuer to call (on the provided queue) when operational certificates need to be provided during commissioning.

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
func setOperationalCertificateIssuer(_ operationalCertificateIssuer: any MTROperationalCertificateIssuer, queue: dispatch_queue_t)
```

```objc
- (void) setOperationalCertificateIssuer:(id<MTROperationalCertificateIssuer>) operationalCertificateIssuer queue:(dispatch_queue_t) queue;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerparameters/setoperationalcertificateissuer(_:queue:))*