# LowLevelDeformation.Pipeline

**Framework**: RealityKit  
**Kind**: class  
**Role**: Class

A compiled compute pipeline for a specific combination of mesh layouts and deformer stages.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final class Pipeline
```

## Overview

Create a pipeline once and reuse it across frames.

## Topics

### Creating a pipeline
- [LowLevelDeformation.Pipeline.Descriptor](./pipeline/descriptor.md)
  An object that describes the vertex layouts and deformer stages for a pipeline.

## See Also

### Encoding deformation work
- [func encode(into: any MTLComputeCommandEncoder) throws](./encode%28into%29.md)
  Encodes the configured deformation passes into the given command encoder.
- [LowLevelDeformation.Error](./error.md)
  The error type thrown by every throwing method and initializer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowleveldeformation/pipeline)*