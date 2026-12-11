# read(commandBuffer:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Returns a Metal buffer containing the current transform data for GPU read operations.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func read(commandBuffer: (any MTLCommandBuffer)?) -> any MTLBuffer
```

## Return Value

A `MTLBuffer` ready for GPU read operations.

## Discussion

The renderer waits for the provided command buffer to complete before discarding the buffer.

## Parameters

- `commandBuffer`: The command buffer that reads from this buffer, or `nil` to skip synchronization.

## See Also

### Reading transform data
- [func read<R, E>((consuming Span<float4x4>) throws(E) -> R) throws(E) -> R](./read%28_%29.md)
  Reads the current transform data synchronously on the CPU.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelinstancetransformresource/read(commandbuffer:))*