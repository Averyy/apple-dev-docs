# nocSigner

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Keypair used to sign operational certificates.  This is the root CA keypair if not using an intermediate CA, the intermediate CA’s keypair otherwise.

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
@NSCopying
var nocSigner: (any MTRKeypair)? { get }
```

```objc
@property (nonatomic, copy, readonly, nullable) id<MTRKeypair> nocSigner;
```

## Discussion

Allowed to be nil if this controller will not be issuing internally-generated operational certificates.  In that case, the MTRDeviceControllerStartupParams object must be initialized using initWithIPK:operationalKeypair:operationalCertificate:intermediateCertificate:rootCertificate: (to provide the operational credentials for t2he controller itself).


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams/nocsigner)*