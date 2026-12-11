# setVertices(_:offset:semantic:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Binds a Metal buffer to the vertex attribute with the specified semantic.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
func setVertices(_ buffer: any MTLBuffer, offset: Int, semantic: LowLevelDeformation.VertexSemantic) throws
```

## Discussion

> **Throws**: If the semantic is absent from the descriptor, if `offset` is out of bounds for `buffer`, or if the buffer is too small for the declared stride and vertex count.

## Parameters

- `buffer`: The Metal buffer containing the vertex data.
- `offset`: The byte offset into `buffer` where the vertex data begins.
- `semantic`: The vertex semantic of the attribute to bind.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowleveldeformation/mesh/setvertices(_:offset:semantic:))*