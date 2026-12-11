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


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/init(resources:))*