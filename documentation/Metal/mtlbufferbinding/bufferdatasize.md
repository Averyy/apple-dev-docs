# bufferDataSize

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The size, in bytes, of each element in the buffer.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
var bufferDataSize: Int { get }
```

```objc
@property (readonly) NSUInteger bufferDataSize;
```

## Discussion

This value is `sizeof(T)` for a parameter such as `device T *argName`.

## See Also

### Inspecting the buffer layout
- [var bufferAlignment: Int](./bufferalignment.md)
  The minimum alignment, in bytes, of the start offset in the buffer.
- [var bufferDataType: MTLDataType](./bufferdatatype.md)
  The data type of each element in the buffer.
- [var bufferStructType: MTLStructType?](./bufferstructtype.md)
  The struct layout of each element in the buffer.
- [var bufferPointerType: MTLPointerType?](./bufferpointertype.md)
  An object that describes the properties of the buffer’s pointer type.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlbufferbinding/bufferdatasize)*