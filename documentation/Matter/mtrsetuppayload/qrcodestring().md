# qrCodeString()

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Creates a QR Code payload from this setup payload. Returns nil if this payload cannot be represented as a valid QR Code.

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
func qrCodeString() -> String?
```

```objc
- (NSString *) qrCodeString;
```

## Discussion

The following properties must be populated for a valid QR Code:

- setupPasscode
- discriminator (must be long)
- discoveryCapabilities (not MTRDiscoveryCapabilitiesUnknown)

If this object represents a `concatenated` payload, then this property will include the QR Code strings of all the underlying `subPayloads.`


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsetuppayload/qrcodestring())*