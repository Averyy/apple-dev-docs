# update(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Updates the transform data in place synchronously on the CPU.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func update<R, E>(_ body: @_lifetime(0: copy 0) (inout MutableSpan<float4x4>) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Discussion

You pass a closure that receives a mutable span representing the transform data, which the closure may modify. This span is valid only for the duration of the closure.

> **Throws**: Any error thrown by `body`.

## Parameters

- `body`: A closure that receives a mutable span over the transform data for in-place modification.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelinstancetransformresource/update(_:))*