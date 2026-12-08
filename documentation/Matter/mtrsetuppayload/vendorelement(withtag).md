# vendorElement(withTag:)

**Framework**: Matter  
**Kind**: method  
**Role**: Instance Method

Returns the Manufacturer-specific extension element with the specified tag, if any. The tag must be in the range 0x80 - 0xFF.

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
func vendorElement(withTag tag: NSNumber) -> MTROptionalQRCodeInfo?
```

```objc
- (MTROptionalQRCodeInfo *) vendorElementWithTag:(NSNumber *) tag;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsetuppayload/vendorelement(withtag:))*