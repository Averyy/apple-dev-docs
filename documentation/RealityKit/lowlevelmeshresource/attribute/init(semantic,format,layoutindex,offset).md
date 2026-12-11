# init(semantic:format:layoutIndex:offset:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates an attribute with the given semantic, format, layout index, and byte offset.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(semantic: LowLevelMeshResource.VertexSemantic, format: MTLVertexFormat, layoutIndex: Int = 0, offset: Int)
```

## Parameters

- `semantic`: The semantic describing how the renderer interprets this attribute.
- `format`: The Metal vertex format of the attribute.
- `layoutIndex`: The index of the layout that contains this attribute. Defaults to `0`.
- `offset`: The byte offset of this attribute from the start of the vertex data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmeshresource/attribute/init(semantic:format:layoutindex:offset:))*