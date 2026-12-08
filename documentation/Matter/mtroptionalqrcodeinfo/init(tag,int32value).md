# init(tag:int32Value:)

**Framework**: Matter  
**Kind**: init  
**Role**: Initializer

Initializes the object with a tag and int32 value. The tag must be in the range 0x80 - 0xFF.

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
init(tag: NSNumber, int32Value value: Int32)
```

```objc
- (instancetype) initWithTag:(NSNumber *) tag int32Value:(int32_t) value;
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtroptionalqrcodeinfo/init(tag:int32value:))*