# makePipeline(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Creates a compute pipeline synchronously.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func makePipeline(_ descriptor: LowLevelDeformation.Pipeline.Descriptor) throws -> LowLevelDeformation.Pipeline
```

**Other overloads**:

```swift
nonisolated(nonsending)
final func makePipeline(_ descriptor: LowLevelDeformation.Pipeline.Descriptor) async throws -> LowLevelDeformation.Pipeline
```

## Discussion

> **Throws**: If the descriptor is invalid.

## Parameters

- `descriptor`: An object that describes the vertex layouts and deformer stages.

## See Also

### Creating deformation pipelines
- [func makeDeformation(pipeline: LowLevelDeformation.Pipeline, descriptor: LowLevelDeformation.Descriptor) throws -> LowLevelDeformation](./makedeformation%28pipeline,descriptor%29.md)
  Creates a deformation bound to a compiled pipeline.
- [func makePipeline(LowLevelDeformation.Pipeline.Descriptor) async throws -> LowLevelDeformation.Pipeline](./makepipeline%28_%29-6625d.md)
  Creates a compute pipeline asynchronously.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowleveldeformationcontext/makepipeline(_:)-5mxko)*