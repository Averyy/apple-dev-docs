# init(configuration:renderContext:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Asynchronously compiles all shader and pipeline resources for the given configuration and render context.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
nonisolated(nonsending)
init(configuration: LowLevelRenderer.Configuration, renderContext: any LowLevelRenderContext) async throws
```

## Discussion

> **Throws**: An error if shader or pipeline compilation fails.

## Parameters

- `configuration`: The renderer configuration that determines which pipelines to compile.
- `renderContext`: The render context that provides the Metal device and factory methods.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/resources/init(configuration:rendercontext:))*