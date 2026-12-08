# vendorID

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The identifier of the vendor whose product this image is meant for.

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
var vendorID: NSNumber { get set }
```

```objc
@property (nonatomic, copy) NSNumber * vendorID;
```

## Discussion

This field can be compared to the vendor id received in the Query Image command to determine whether an image matches.

This field may be 0, in which case the image might apply to products from more than one vendor.  If it’s nonzero, it must match the vendor id in Query Image for this image to be considered.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotaheader/vendorid)*