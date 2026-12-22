# vertexLayouts

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The vertex buffer layouts.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var vertexLayouts: [LowLevelMeshResource.Layout] { get set }
```

## Discussion

You assign a layout to each vertex attribute with [`layoutIndex`](../attribute/layoutindex.md).

## See Also

### Describing the buffers
- [var indexType: MTLIndexType](./indextype.md)
  The data type of the values stored in the index buffer.
- [var vertexAttributes: [LowLevelMeshResource.Attribute]](./vertexattributes.md)
  The vertex input attributes.
- [var vertexBufferCount: Int](./vertexbuffercount.md)
  The number of buffers this descriptor uses.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmeshresource/descriptor-swift.struct/vertexlayouts)*