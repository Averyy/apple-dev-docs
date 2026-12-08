# operationalKeypair

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Operational keypair to use.  If operationalCertificate is not nil, the public key must match operationalCertificate.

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
var operationalKeypair: (any MTRKeypair)? { get set }
```

```objc
@property (nonatomic, strong, nullable) id<MTRKeypair> operationalKeypair;
```

## Discussion

If not nil, and if operationalCertificate is nil, a new operational certificate will be generated for the given operationalKeypair.  The node id for that certificate will be determined as described in the documentation for nodeID.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams/operationalkeypair)*