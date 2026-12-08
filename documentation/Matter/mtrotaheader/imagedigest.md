# imageDigest

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

A digest of the payload that follows the header.  Can be used to verify that the payload is not truncated or corrupted.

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
var imageDigest: Data { get set }
```

```objc
@property (nonatomic, copy) NSData * imageDigest;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrotaheader/imagedigest)*