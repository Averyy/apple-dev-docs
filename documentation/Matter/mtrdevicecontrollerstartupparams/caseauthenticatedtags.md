# caseAuthenticatedTags

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

CASE authenticated tags to use for this controller’s operational certificate.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 17.0+
- macOS 14.0+
- tvOS 17.0+
- visionOS 1.0+
- watchOS 10.0+

## Declaration

```swift
var caseAuthenticatedTags: Set<NSNumber>? { get set }
```

```objc
@property (nonatomic, copy, nullable) NSSet<NSNumber *> * caseAuthenticatedTags;
```

## Discussion

Only allowed to be not nil if nodeID is not nil.  In particular, if operationalCertificate is not nil, must be nil.  The provided operational certificate will be used as-is.

If not nil, must contain at most 3 numbers, which are expected to be 32-bit unsigned Case Authenticated Tag values.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevicecontrollerstartupparams/caseauthenticatedtags)*