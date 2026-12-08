# csrElementsTLV

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

TLV-encoded nocsr-elements structure.  This includes the “csr” and “csrNonce” fields, and can include additional vendor-specific information.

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
var csrElementsTLV: Data { get }
```

```objc
@property (nonatomic, copy, readonly) MTRTLVBytes csrElementsTLV;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtroperationalcsrinfo/csrelementstlv)*