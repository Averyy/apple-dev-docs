# init(resources:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a renderer using pre-compiled GPU resources.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(resources: LowLevelRenderer.Resources) throws(LowLevelRendererError)
```

## Discussion

> **Throws**: An error if GPU buffer allocation fails.

## Parameters

- `resources`: Pre-compiled GPU resources for this renderer’s configuration.

## See Also

### Creating a renderer
- [convenience init(configuration: LowLevelRenderer.Configuration, renderContext: any LowLevelRenderContext) async throws](./init%28configuration,rendercontext%29.md)
  Creates a renderer, asynchronously compiling all required GPU resources.
- [LowLevelRenderer.Configuration](./configuration.md)
  The configuration for a renderer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/init(resources:))*