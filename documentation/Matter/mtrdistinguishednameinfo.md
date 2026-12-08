# MTRDistinguishedNameInfo

**Framework**: Matter  
**Kind**: class  
**Role**: Class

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
class MTRDistinguishedNameInfo
```

```objc
@interface MTRDistinguishedNameInfo : NSObject
```

## Topics

### Instance Properties
- [var caseAuthenticatedTags: Set<NSNumber>](./mtrdistinguishednameinfo/caseauthenticatedtags.md)
  The set of CASE Authenticated Tags contained in the DN.  Maybe be non-empty for the subject of a valid node operational certificate.
- [var fabricID: NSNumber?](./mtrdistinguishednameinfo/fabricid.md)
- [var intermediateCACertificateID: NSNumber?](./mtrdistinguishednameinfo/intermediatecacertificateid.md)
  The `ICAC` ID contained in the DN, if any.  Will be non-nil for the subject of a valid intermediate certificate.
- [var nodeID: NSNumber?](./mtrdistinguishednameinfo/nodeid.md)
  The Node ID contained in the DN, if any.  Will be non-nil for the subject of a valid node operational certificate.
- [var rootCACertificateID: NSNumber?](./mtrdistinguishednameinfo/rootcacertificateid.md)
  The `RCAC` ID contained in the DN, if any.  Will be non-nil for the subject of a valid root certificate.

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdistinguishednameinfo)*