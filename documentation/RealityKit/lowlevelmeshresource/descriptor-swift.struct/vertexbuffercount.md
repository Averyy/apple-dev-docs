# vertexBufferCount

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The number of buffers this descriptor uses.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var vertexBufferCount: Int { get }
```

## Discussion

The value derives from the maximum `bufferIndex` specified across `vertexLayouts`.

## See Also

### Describing the buffers
- [var indexType: MTLIndexType](./indextype.md)
  The data type of the values stored in the index buffer.
- [var vertexAttributes: [LowLevelMeshResource.Attribute]](./vertexattributes.md)
  The vertex input attributes.
- [var vertexLayouts: [LowLevelMeshResource.Layout]](./vertexlayouts.md)
  The vertex buffer layouts.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmeshresource/descriptor-swift.struct/vertexbuffercount)*