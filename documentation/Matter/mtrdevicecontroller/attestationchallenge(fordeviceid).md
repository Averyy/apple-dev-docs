# attestationChallenge(forDeviceID:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Return the attestation challenge for the secure session of the device being commissioned.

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
func attestationChallenge(forDeviceID deviceID: NSNumber) -> Data?
```

```objc
- (NSData *) attestationChallengeForDeviceID:(NSNumber *) deviceID;
```

## Discussion

Attempts to retrieve the attestation challenge for a commissionee with the given Device ID. Returns nil if given Device ID does not match an active commissionee, or if a Secure Session is not availale.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontroller/attestationchallenge(fordeviceid:))*