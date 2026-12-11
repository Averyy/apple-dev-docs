# init(buffer:offset:size:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a slice referencing a sub-range of the given buffer.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(buffer: LowLevelBufferResource, offset: Int, size: Int) throws(LowLevelRenderContextError)
```

## Discussion

> **Throws**: [`LowLevelRenderContextError`](../lowlevelrendercontexterror.md) if `offset` or `size` fall outside the buffer’s allocated capacity.

## Parameters

- `buffer`: The buffer this slice references.
- `offset`: The byte offset into `buffer` at which this slice begins.
- `size`: The size of this slice, in bytes.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelbufferslice/init(buffer:offset:size:))*