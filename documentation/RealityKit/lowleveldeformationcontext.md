# LowLevelDeformationContext

**Framework**: RealityKit  
**Kind**: class  
**Role**: Class

An object that manages shared resources for [`LowLevelDeformation`](./lowleveldeformation.md) instances.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final class LowLevelDeformationContext
```

## Topics

### Creating a deformation context
- [init(any MTLDevice) throws](./lowleveldeformationcontext/init%28_%29.md)
  Creates a context targeting the specified Metal device.
### Creating deformation pipelines
- [func makeDeformation(pipeline: LowLevelDeformation.Pipeline, descriptor: LowLevelDeformation.Descriptor) throws -> LowLevelDeformation](./lowleveldeformationcontext/makedeformation%28pipeline,descriptor%29.md)
  Creates a deformation bound to a compiled pipeline.
- [func makePipeline(LowLevelDeformation.Pipeline.Descriptor) throws -> LowLevelDeformation.Pipeline](./lowleveldeformationcontext/makepipeline%28_%29-5mxko.md)
  Creates a compute pipeline synchronously.
- [func makePipeline(LowLevelDeformation.Pipeline.Descriptor) async throws -> LowLevelDeformation.Pipeline](./lowleveldeformationcontext/makepipeline%28_%29-6625d.md)
  Creates a compute pipeline asynchronously.
### Accessing the device
- [let device: any MTLDevice](./lowleveldeformationcontext/device.md)
  The Metal device this context targets.
### Instance Methods
- [func makePipeline(_:)](./lowleveldeformationcontext/makepipeline%28_%29.md)
  Creates a compute pipeline synchronously.

## See Also

### Low-level deformation
- [class LowLevelDeformation](./lowleveldeformation.md)
  An object that encodes blend-shape, skinning, and renormalization passes into a Metal compute command encoder.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowleveldeformationcontext)*