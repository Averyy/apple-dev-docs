# ComputeStream

**Framework**: Core AI  
**Kind**: class  
**Role**: Class

A stream of work to be run asynchronously.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
final class ComputeStream
```

## Overview

A compute stream is what is provided to [`encode(inputs:states:outputViews:to:)`](./inferencefunction/encode%28inputs,states,outputviews,to%29.md) to encode the work onto the stream. Multiple inferences encoded to the same stream are serialized as needed based on the the values read/written.

## Topics

### Creating a stream
- [convenience init()](./computestream/init%28%29.md)
  Initialize an empty compute stream.
- [init(commandQueue: any MTLCommandQueue)](./computestream/init%28commandqueue%29.md)
  Initialize a compute stream which will encode its work to the provided command queue.
### Waiting for work to finish
- [func currentWorkCompleted() async](./computestream/currentworkcompleted%28%29.md)
  Waits for all previous work encoded to this stream to be complete.

## See Also

### Inference
- [struct InferenceFunction](./inferencefunction.md)
  A function that performs inference on input values and produces output values.
- [struct InferenceFunctionDescriptor](./inferencefunctiondescriptor.md)
  A description of an inference function’s signature.
- [struct InferenceValue](./inferencevalue.md)
  A value that an inference function accepts as input or produces as output.
- [struct ImageDescriptor](./imagedescriptor.md)
  A description of an image’s dimensions and pixel format.
- [Background Inference](../BundleResources/entitlements/com.apple.developer.background-tasks.continued-processing.inference.md)
  An entitlement that lets a background task run inference on the Neural Engine.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/computestream)*