# subscript(_:)

**Framework**: RealityKit  
**Kind**: subscript  
**Role**: Instance Subscript  
**Required**: Yes

The buffer for a given semantic. There can only be one buffer for any given ID.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 26.0+
- visionOS

## Declaration

```swift
subscript<S>(semantic: S) -> MeshBuffer<S.Element>? where S : MeshBufferSemantic { get set }
```

## See Also

### Accessing all buffers
- [var buffers: [MeshBuffers.Identifier : AnyMeshBuffer]](./buffers.md)
  Descriptors for the buffers.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/meshbuffercontainer/subscript(_:))*