# objectPayloadDataSize

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The size, in bytes, of the payload type as the shader declares it.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
var objectPayloadDataSize: Int { get }
```

```objc
@property (readonly) NSUInteger objectPayloadDataSize;
```

## Discussion

This value is `sizeof(T)` for the payload type `T`.

## See Also

### Inspecting the payload layout
- [var objectPayloadAlignment: Int](./objectpayloadalignment.md)
  The alignment, in bytes, of the payload type.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlobjectpayloadbinding/objectpayloaddatasize)*