# vendorID

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The vendor ID from the Device Attestation Certificate. May be nil only if attestation verification failed.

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
var vendorID: NSNumber? { get }
```

```objc
@property (nonatomic, readonly, nullable) NSNumber * vendorID;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdeviceattestationdeviceinfo/vendorid)*