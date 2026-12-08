# bufferDataType

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The data type of each element in the buffer.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
var bufferDataType: MTLDataType { get }
```

```objc
@property (readonly) MTLDataType bufferDataType;
```

## Discussion

For example, the value is [`MTLDataType.float4`](../mtldatatype/float4.md) for a parameter such as `device float4 *argName`. When the element is a struct, the value is [`MTLDataType.struct`](../mtldatatype/struct.md).

## See Also

### Inspecting the buffer layout
- [var bufferAlignment: Int](./bufferalignment.md)
  The minimum alignment, in bytes, of the start offset in the buffer.
- [var bufferDataSize: Int](./bufferdatasize.md)
  The size, in bytes, of each element in the buffer.
- [var bufferStructType: MTLStructType?](./bufferstructtype.md)
  The struct layout of each element in the buffer.
- [var bufferPointerType: MTLPointerType?](./bufferpointertype.md)
  An object that describes the properties of the buffer’s pointer type.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlbufferbinding/bufferdatatype)*