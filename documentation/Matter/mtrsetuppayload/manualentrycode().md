# manualEntryCode()

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Creates a Manual Pairing Code from this setup payload. Returns nil if this payload cannot be represented as a valid Manual Pairing Code.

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
func manualEntryCode() -> String?
```

```objc
- (NSString *) manualEntryCode;
```

## Discussion

The following properties must be populated for a valid Manual Pairing Code:

- setupPasscode
- discriminator (short or long)

In most cases the pairing code will be 11 digits long. If the payload indicates a `commissioningFlow` other than `MTRCommissioningFlowStandard`, a 21 digit code will be produced that includes the vendorID and productID values.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsetuppayload/manualentrycode())*