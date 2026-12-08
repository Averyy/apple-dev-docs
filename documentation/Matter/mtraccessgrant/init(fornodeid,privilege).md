# init(forNodeID:privilege:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Grant access at the provided level to a specific node on the fabric.  The provided nodeID must be an operational node identifier.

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
init?(forNodeID nodeID: NSNumber, privilege: MTRAccessControlEntryPrivilege)
```

```objc
+ (MTRAccessGrant *) accessGrantForNodeID:(NSNumber *) nodeID privilege:(MTRAccessControlEntryPrivilege) privilege;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtraccessgrant/init(fornodeid:privilege:))*