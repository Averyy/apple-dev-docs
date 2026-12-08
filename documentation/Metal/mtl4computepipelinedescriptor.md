# MTL4ComputePipelineDescriptor

**Framework**: Metal  
**Kind**: class  
**Role**: Class

Describes a compute pipeline state.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 26.0+
- visionOS 26.0+

## Declaration

```swift
class MTL4ComputePipelineDescriptor
```

```objc
@interface MTL4ComputePipelineDescriptor : MTL4PipelineDescriptor
```

## Topics

### Configuring the compute execution environment
- [var computeFunctionDescriptor: MTL4FunctionDescriptor?](./mtl4computepipelinedescriptor/computefunctiondescriptor.md)
  A descriptor representing the compute pipeline’s function.
- [var threadGroupSizeIsMultipleOfThreadExecutionWidth: Bool](./mtl4computepipelinedescriptor/threadgroupsizeismultipleofthreadexecutionwidth.md)
  A boolean value indicating whether each dimension of the threadgroup size is a multiple of its corresponding thread execution width.
- [var maxTotalThreadsPerThreadgroup: Int](./mtl4computepipelinedescriptor/maxtotalthreadsperthreadgroup.md)
  The maximum total number of threads that Metal can execute in a single threadgroup for the compute function.
- [var requiredThreadsPerThreadgroup: MTLSize](./mtl4computepipelinedescriptor/requiredthreadsperthreadgroup.md)
  The required number of threads per threadgroup for compute dispatches.
### Configuring compute pass progress settings
- [var forwardProgressUsage: MTLForwardProgressUsage](./mtl4computepipelinedescriptor/forwardprogressusage.md)
  A scheduling strategy for code that blocks across SIMD groups.
- [var contentionRelief: MTLContentionRelief](./mtl4computepipelinedescriptor/contentionrelief.md)
  A contention relief strategy the compiler applies to the pipeline.
- [var optimizeForPersistentKernel: Bool](./mtl4computepipelinedescriptor/optimizeforpersistentkernel.md)
  A Boolean value that indicates whether Metal tunes the pipeline for persistent threads.
### Configuring indirect command buffers
- [var supportIndirectCommandBuffers: MTL4IndirectCommandBufferSupportState](./mtl4computepipelinedescriptor/supportindirectcommandbuffers.md)
  A value indicating whether the pipeline supports Metal indirect command buffers.
### Linking functions to the pipeline
- [var staticLinkingDescriptor: MTL4StaticLinkingDescriptor?](./mtl4computepipelinedescriptor/staticlinkingdescriptor.md)
  An object that contains information about functions to link to the compute pipeline.
- [var supportBinaryLinking: Bool](./mtl4computepipelinedescriptor/supportbinarylinking.md)
  A boolean value indicating whether the compute pipeline supports linking binary functions.
### Resetting to defaults
- [func reset()](./mtl4computepipelinedescriptor/reset%28%29.md)
  Resets the descriptor to its default values.

## Relationships

### Inherits From
- [MTL4PipelineDescriptor](./mtl4pipelinedescriptor.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)

## See Also

### Configuring a compute pipeline state
- [class MTLComputePipelineDescriptor](./mtlcomputepipelinedescriptor.md)
  An instance describing the desired GPU state for a kernel call in a compute pass.
- [protocol MTLComputePipelineState](./mtlcomputepipelinestate.md)
  An interface that represents a GPU pipeline configuration for running kernels in a compute pass.
- [enum MTLForwardProgressUsage](./mtlforwardprogressusage.md)
  Options for how a pipeline depends on blocking synchronization across SIMD groups.
- [enum MTLContentionRelief](./mtlcontentionrelief.md)
  Options that control whether the compiler inserts contention relief.
- [class MTLStageInputOutputDescriptor](./mtlstageinputoutputdescriptor.md)
  A description of the input and output data of a function.
- [class MTLPipelineBufferDescriptor](./mtlpipelinebufferdescriptor.md)
  The mutability options for a buffer that a render or compute pipeline uses.
- [class MTLPipelineBufferDescriptorArray](./mtlpipelinebufferdescriptorarray.md)
  An array of pipeline buffer descriptors.
- [struct MTLPipelineOption](./mtlpipelineoption.md)
  Options that determine how Metal prepares the pipeline.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtl4computepipelinedescriptor)*