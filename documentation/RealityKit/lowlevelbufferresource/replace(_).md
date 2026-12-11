# replace(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Replaces the entire contents of the buffer resource synchronously on the CPU.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func replace<R, E>(_ body: @_lifetime(0: copy 0) (inout MutableRawSpan) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Discussion

You pass a closure that receives a mutable span representing the contents of the buffer resource. Upon entry the buffer resource’s contents are undefined; the closure is responsible for populating it with valid data. This span is valid only for the duration of the closure.

> **Throws**: Any error thrown by `body`.

## Parameters

- `body`: A closure that receives a mutable span over the buffer’s bytes and fully populates it.

## See Also

### Replacing buffer contents
- [func replace(commandBuffer: (any MTLCommandBuffer)?) -> any MTLBuffer](./replace%28commandbuffer%29.md)
  Returns a Metal buffer you populate on the GPU with the new contents of the buffer resource.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelbufferresource/replace(_:))*