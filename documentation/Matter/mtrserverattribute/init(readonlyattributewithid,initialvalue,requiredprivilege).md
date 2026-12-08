# init(readonlyAttributeWithID:initialValue:requiredPrivilege:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Initialize as a readonly attribute.  The value is a data-value as documented in MTRBaseDevice.h.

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
init?(readonlyAttributeWithID attributeID: NSNumber, initialValue value: [String : Any], requiredPrivilege: MTRAccessControlEntryPrivilege)
```

```objc
- (instancetype) initReadonlyAttributeWithID:(NSNumber *) attributeID initialValue:(NSDictionary<NSString *,id> *) value requiredPrivilege:(MTRAccessControlEntryPrivilege) requiredPrivilege;
```

## Discussion

Will fail if the attribute ID is not valid per the Matter specification or the attribute value is not a valid data-value.

requiredPrivilege is the privilege required to read the attribute. This initializer may fail if the provided attributeID is a global attribute and the provided requiredPrivilege value is not correct for that attribute ID.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrserverattribute/init(readonlyattributewithid:initialvalue:requiredprivilege:))*