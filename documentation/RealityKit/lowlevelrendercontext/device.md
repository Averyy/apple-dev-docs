# device

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The Metal device that backs this render context.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var device: any MTLDevice { get }
```

## See Also

### Accessing the render context
- [var shaderGraph: any LowLevelRenderContextShaderGraph](./shadergraph.md)
  The ShaderGraph function creation interface for this render context.
- [var lighting: any LowLevelRenderContextLighting](./lighting.md)
  The lighting function creation interface for this context.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrendercontext/device)*