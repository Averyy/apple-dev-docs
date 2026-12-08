# caseAuthenticatedTags

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The set of CASE Authenticated Tags contained in the DN.  Maybe be non-empty for the subject of a valid node operational certificate.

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
var caseAuthenticatedTags: Set<NSNumber> { get }
```

```objc
@property (readonly) NSSet<NSNumber *> * caseAuthenticatedTags;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdistinguishednameinfo/caseauthenticatedtags)*