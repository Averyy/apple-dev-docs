# MTROptionalQRCodeInfo

**Framework**: Matter  
**Kind**: class  
**Role**: Class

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
class MTROptionalQRCodeInfo
```

```objc
@interface MTROptionalQRCodeInfo : NSObject
```

## Topics

### Initializers
- [init(tag: NSNumber, int32Value: Int32)](./mtroptionalqrcodeinfo/init%28tag,int32value%29.md)
  Initializes the object with a tag and int32 value. The tag must be in the range 0x80 - 0xFF.
- [init(tag: NSNumber, stringValue: String)](./mtroptionalqrcodeinfo/init%28tag,stringvalue%29.md)
  Initializes the object with a tag and string value. The tag must be in the range 0x80 - 0xFF.
### Instance Properties
- [var infoType: NSNumber](./mtroptionalqrcodeinfo/infotype.md)
- [var integerValue: NSNumber?](./mtroptionalqrcodeinfo/integervalue.md)
  The value held in this extension element, if `type` is an integer type, or nil otherwise.
- [var stringValue: String?](./mtroptionalqrcodeinfo/stringvalue.md)
  The value held in this extension element, if `type` is `MTROptionalQRCodeInfoTypeString`, or nil otherwise.
- [var tag: NSNumber](./mtroptionalqrcodeinfo/tag.md)
  The vendor-specific TLV tag number for this information item.
- [var type: MTROptionalQRCodeInfoType](./mtroptionalqrcodeinfo/type.md)
### Instance Methods
- [func setIntegerValue(NSNumber)](./mtroptionalqrcodeinfo/setintegervalue%28_%29.md)
- [func setStringValue(String)](./mtroptionalqrcodeinfo/setstringvalue%28_%29.md)
- [func setTag(NSNumber)](./mtroptionalqrcodeinfo/settag%28_%29.md)
- [func setType(MTROptionalQRCodeInfoType)](./mtroptionalqrcodeinfo/settype%28_%29.md)
- [- init](./mtroptionalqrcodeinfo/init.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [Copyable](../Swift/copyable.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Escapable](../Swift/escapable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtroptionalqrcodeinfo)*