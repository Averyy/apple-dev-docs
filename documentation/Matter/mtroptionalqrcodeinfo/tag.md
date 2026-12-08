# tag

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The vendor-specific TLV tag number for this information item.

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
var tag: NSNumber { get }
```

```objc
@property (nonatomic, copy, readonly) NSNumber * tag;
```

## Discussion

Vendor-specific elements have tags in the range 0x80 - 0xFF.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtroptionalqrcodeinfo/tag)*