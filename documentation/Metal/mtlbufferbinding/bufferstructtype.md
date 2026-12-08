# bufferStructType

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The struct layout of each element in the buffer.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
var bufferStructType: MTLStructType? { get }
```

```objc
@property (readonly, nullable) MTLStructType * bufferStructType;
```

## Discussion

The value is `nil` unless both of these conditions are true:

- [`bufferDataType`](./bufferdatatype.md) is [`MTLDataType.struct`](../mtldatatype/struct.md).
- You request buffer type information when you create the pipeline state.

To request buffer type information:

- For a Metal 3 pipeline state, use [`bufferTypeInfo`](../mtlpipelineoption/buffertypeinfo.md).
- For a Metal 4 pipeline state, include [`bufferTypeInfo`](../mtl4shaderreflection/buffertypeinfo.md) in an instance of [`shaderReflection`](../mtl4pipelineoptions/shaderreflection.md).

## See Also

### Inspecting the buffer layout
- [var bufferAlignment: Int](./bufferalignment.md)
  The minimum alignment, in bytes, of the start offset in the buffer.
- [var bufferDataSize: Int](./bufferdatasize.md)
  The size, in bytes, of each element in the buffer.
- [var bufferDataType: MTLDataType](./bufferdatatype.md)
  The data type of each element in the buffer.
- [var bufferPointerType: MTLPointerType?](./bufferpointertype.md)
  An object that describes the properties of the buffer’s pointer type.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlbufferbinding/bufferstructtype)*