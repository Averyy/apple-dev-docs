# replace(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Replaces all transform data synchronously on the CPU.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func replace<R, E>(_ body: @_lifetime(0: copy 0) (inout MutableSpan<float4x4>) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Discussion

You pass a closure that receives a mutable span representing the transform data. Upon entry the transform data is undefined; the closure is responsible for populating it with valid data. This span is valid only for the duration of the closure.

> **Throws**: Any error thrown by `body`.

## Parameters

- `body`: A closure that receives a mutable span over the transform data and fully populates it.

## See Also

### Replacing transform data
- [func replace(commandBuffer: (any MTLCommandBuffer)?) -> any MTLBuffer](./replace%28commandbuffer%29.md)
  Returns a Metal buffer you populate on the GPU with the new transform data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelinstancetransformresource/replace(_:))*