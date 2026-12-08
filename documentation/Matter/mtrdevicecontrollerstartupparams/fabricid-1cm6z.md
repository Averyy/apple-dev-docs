# fabricID

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Fabric id for the controller.  Must be set to a nonzero value.  This is scoped by the root public key, which is determined as follows:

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
@NSCopying
var fabricID: NSNumber { get }
```

```objc
@property (nonatomic, copy, readonly) NSNumber * fabricID;
```

## Discussion

- If a root certificate is provided, it is the public key of the root certificate.
- If a root certificate is not provided, the root public key is the public key of the nocSigner keypair, since in this case we are not using an intermediate certificate.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams/fabricid-1cm6z)*