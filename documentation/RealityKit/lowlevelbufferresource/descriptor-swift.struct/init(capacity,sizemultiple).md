# init(capacity:sizeMultiple:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a buffer descriptor with the given capacity and size alignment.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(capacity: Int, sizeMultiple: Int = 16)
```

## Parameters

- `capacity`: The capacity of the buffer, in bytes.
- `sizeMultiple`: The required alignment of the buffer’s size, in bytes. Defaults to `16`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelbufferresource/descriptor-swift.struct/init(capacity:sizemultiple:))*