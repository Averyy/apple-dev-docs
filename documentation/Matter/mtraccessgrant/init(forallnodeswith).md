# init(forAllNodesWith:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Grant access to any node on the fabric, as long as it’s communicating with us over a unicast authenticated channel.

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
init(forAllNodesWith privilege: MTRAccessControlEntryPrivilege)
```

```objc
+ (MTRAccessGrant *) accessGrantForAllNodesWithPrivilege:(MTRAccessControlEntryPrivilege) privilege;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtraccessgrant/init(forallnodeswith:))*