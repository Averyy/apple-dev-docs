# read(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Reads the current transform data synchronously on the CPU.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func read<R, E>(_ body: (consuming Span<float4x4>) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Discussion

You pass a closure that receives a read-only span representing the transform data. This span is valid only for the duration of the closure.

> **Throws**: Any error thrown by `body`.

## Parameters

- `body`: A closure that receives a read-only span over the transform data.

## See Also

### Reading transform data
- [func read(commandBuffer: (any MTLCommandBuffer)?) -> any MTLBuffer](./read%28commandbuffer%29.md)
  Returns a Metal buffer containing the current transform data for GPU read operations.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelinstancetransformresource/read(_:))*