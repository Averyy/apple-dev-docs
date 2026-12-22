# buffers

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

Descriptors for the buffers.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 26.0+
- visionOS

## Declaration

```swift
var buffers: [MeshBuffers.Identifier : AnyMeshBuffer] { get }
```

## See Also

### Accessing all buffers
- [subscript<S>(S) -> MeshBuffer<S.Element>?](./subscript%28_%29.md)
  The buffer for a given semantic. There can only be one buffer for any given ID.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/meshbuffercontainer/buffers)*