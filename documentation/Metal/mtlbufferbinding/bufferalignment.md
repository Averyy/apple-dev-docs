# bufferAlignment

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The minimum alignment, in bytes, of the start offset in the buffer.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
var bufferAlignment: Int { get }
```

```objc
@property (readonly) NSUInteger bufferAlignment;
```

## Discussion

This value is the alignment of the element type `T` for a parameter such as `device T *argName`.

## See Also

### Inspecting the buffer layout
- [var bufferDataSize: Int](./bufferdatasize.md)
  The size, in bytes, of each element in the buffer.
- [var bufferDataType: MTLDataType](./bufferdatatype.md)
  The data type of each element in the buffer.
- [var bufferStructType: MTLStructType?](./bufferstructtype.md)
  The struct layout of each element in the buffer.
- [var bufferPointerType: MTLPointerType?](./bufferpointertype.md)
  An object that describes the properties of the buffer’s pointer type.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlbufferbinding/bufferalignment)*