# maxVertexBufferCount

**Framework**: RealityKit  
**Kind**: property  
**Role**: Type Property

The maximum number of separate vertex buffers the renderer supports.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
static let maxVertexBufferCount: Int
```

## Discussion

For optimal performance, most apps use one buffer.

## See Also

### Setting capacity limits
- [var vertexCapacity: Int](./vertexcapacity.md)
  The maximum number of vertices to allocate space for.
- [var indexCapacity: Int](./indexcapacity.md)
  The maximum number of indices to allocate space for.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmeshresource/descriptor-swift.struct/maxvertexbuffercount)*