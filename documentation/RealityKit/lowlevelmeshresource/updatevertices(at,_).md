# updateVertices(at:_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Updates a vertex buffer in place synchronously on the CPU.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func updateVertices<R, E>(at index: Int, _ body: @_lifetime(0: copy 0) (inout MutableRawSpan) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Discussion

You pass a closure that receives a mutable span representing the contents of the vertex buffer, which the closure may modify. This span is valid only for the duration of the closure.

> **Throws**: Any error thrown by `body`.

## Parameters

- `index`: The vertex buffer index to update.
- `body`: A closure that receives a mutable span over the buffer’s bytes for in-place modification.

## See Also

### Accessing vertex data
- [func readVertices<R, E>(at: Int, (RawSpan) throws(E) -> R) throws(E) -> R](./readvertices%28at,_%29.md)
  Reads the current contents of a vertex buffer synchronously on the CPU.
- [func replaceVertices<R, E>(at: Int, (inout MutableRawSpan) throws(E) -> R) throws(E) -> R](./replacevertices%28at,_%29.md)
  Replaces the entire contents of a vertex buffer synchronously on the CPU.
- [func readVertices(at: Int, commandBuffer: (any MTLCommandBuffer)?) -> any MTLBuffer](./readvertices%28at,commandbuffer%29.md)
  Returns a Metal buffer containing the current contents of the vertex buffer for GPU read operations.
- [func replaceVertices(at: Int, commandBuffer: (any MTLCommandBuffer)?) -> any MTLBuffer](./replacevertices%28at,commandbuffer%29.md)
  Returns a Metal buffer you populate on the GPU with the new contents of the vertex buffer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmeshresource/updatevertices(at:_:))*