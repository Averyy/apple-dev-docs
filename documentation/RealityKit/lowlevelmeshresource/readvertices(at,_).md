# readVertices(at:_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Reads the current contents of a vertex buffer synchronously on the CPU.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func readVertices<R, E>(at index: Int, _ body: (RawSpan) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Discussion

You pass a closure that receives a read-only span representing the contents of the vertex buffer. This span is valid only for the duration of the closure.

> **Throws**: Any error thrown by `body`.

## Parameters

- `index`: The vertex buffer index to read.
- `body`: A closure that receives a read-only span over the buffer’s bytes.

## See Also

### Accessing vertex data
- [func updateVertices<R, E>(at: Int, (inout MutableRawSpan) throws(E) -> R) throws(E) -> R](./updatevertices%28at,_%29.md)
  Updates a vertex buffer in place synchronously on the CPU.
- [func replaceVertices<R, E>(at: Int, (inout MutableRawSpan) throws(E) -> R) throws(E) -> R](./replacevertices%28at,_%29.md)
  Replaces the entire contents of a vertex buffer synchronously on the CPU.
- [func readVertices(at: Int, commandBuffer: (any MTLCommandBuffer)?) -> any MTLBuffer](./readvertices%28at,commandbuffer%29.md)
  Returns a Metal buffer containing the current contents of the vertex buffer for GPU read operations.
- [func replaceVertices(at: Int, commandBuffer: (any MTLCommandBuffer)?) -> any MTLBuffer](./replacevertices%28at,commandbuffer%29.md)
  Returns a Metal buffer you populate on the GPU with the new contents of the vertex buffer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmeshresource/readvertices(at:_:))*