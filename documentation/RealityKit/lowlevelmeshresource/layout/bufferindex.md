# bufferIndex

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The index of the buffer to use for this layout.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var bufferIndex: Int { get set }
```

## Discussion

Most usage scenarios use only one buffer. Use an index less than [`maxVertexBufferCount`](../descriptor-swift.struct/maxvertexbuffercount.md).

## See Also

### Locating vertex data
- [var bufferOffset: Int](./bufferoffset.md)
  The byte offset into the buffer for the first byte of this layout.
- [var bufferStride: Int](./bufferstride.md)
  The distance, in bytes, between consecutive vertices for attributes using this layout.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmeshresource/layout/bufferindex)*