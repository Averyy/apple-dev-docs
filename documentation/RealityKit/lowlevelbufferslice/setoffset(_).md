# setOffset(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Updates the byte offset of this slice.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
mutating func setOffset(_ offset: Int) throws(LowLevelRenderContextError)
```

## Discussion

> **Throws**: [`LowLevelRenderContextError`](../lowlevelrendercontexterror.md) if the new offset falls outside the buffer’s allocated capacity.

## Parameters

- `offset`: The new byte offset into `buffer` at which this slice begins.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelbufferslice/setoffset(_:))*