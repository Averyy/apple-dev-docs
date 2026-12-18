# init(ipk:fabricID:nocSigner:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Creates startup parameters for a controller that signs operational certificates with the specified keypair.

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
init(ipk: Data, fabricID: NSNumber, nocSigner: any MTRKeypair)
```

```objc
- (instancetype) initWithIPK:(NSData *) ipk fabricID:(NSNumber *) fabricID nocSigner:(id<MTRKeypair>) nocSigner;
```

## Discussion

A controller created from `MTRDeviceControllerStartupParams` initialized with this method can issue operational certificates to the devices it commissions, using `nocSigner` to sign them.

## Parameters

- `ipk`: The identity protection key. It must be 16 bytes in length.
- `fabricID`: The fabric identifier. It must be non-zero.
- `nocSigner`: The keypair that signs the operational certificates that the controller issues.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams/init(ipk:fabricid:nocsigner:)-810ix)*