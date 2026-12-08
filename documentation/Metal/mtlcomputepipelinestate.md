# MTLComputePipelineState

**Framework**: Metal  
**Kind**: protocol  
**Role**: Protocol

An interface that represents a GPU pipeline configuration for running kernels in a compute pass.

**Availability**:
- iOS 8.0+
- iPadOS 8.0+
- Mac Catalyst 13.1+
- macOS 10.11+
- tvOS
- visionOS 1.0+

## Declaration

```swift
protocol MTLComputePipelineState : MTLAllocation, Sendable
```

```objc
@protocol MTLComputePipelineState <MTLAllocation, NSObject>
```

## Mentions

- [Calculating threadgroup and grid sizes](./calculating-threadgroup-and-grid-sizes.md)
- [Improving CPU performance by using argument buffers](./improving-cpu-performance-by-using-argument-buffers.md)

## Overview

The [`MTLComputePipelineState`](./mtlcomputepipelinestate.md) protocol is an interface that represents a specific configuration for the GPU pipeline for a compute pass. Use a pipeline state to configure a compute pass by calling the [`setComputePipelineState(_:)`](./mtlcomputecommandencoder/setcomputepipelinestate%28_%29.md) method of an [`MTLComputeCommandEncoder`](./mtlcomputecommandencoder.md) instance.

To create a pipeline state, call the appropriate [`MTLDevice`](./mtldevice.md) method (see [Pipeline state creation](./pipeline-state-creation.md)). You typically make pipeline states at a noncritical time, like when your app first launches. This is because graphics drivers may need time to evaluate and build each pipeline state. However, you can quickly use and reuse each pipeline state throughout your app’s lifetime.

## Topics

### Identifying a pipeline state
- [var device: any MTLDevice](./mtlcomputepipelinestate/device.md)
  The device instance that created the pipeline state.
- [var gpuResourceID: MTLResourceID](./mtlcomputepipelinestate/gpuresourceid.md)
  An unique identifier that represents the pipeline state, which you can add to an argument buffer.
- [var label: String?](./mtlcomputepipelinestate/label.md)
  A string that helps you identify the compute pipeline state during debugging.
### Checking threadgroup attributes
- [var maxTotalThreadsPerThreadgroup: Int](./mtlcomputepipelinestate/maxtotalthreadsperthreadgroup.md)
  The maximum number of threads in a threadgroup that you can dispatch to the pipeline.
- [var threadExecutionWidth: Int](./mtlcomputepipelinestate/threadexecutionwidth.md)
  The number of threads that the GPU executes simultaneously.
- [var staticThreadgroupMemoryLength: Int](./mtlcomputepipelinestate/staticthreadgroupmemorylength.md)
  The length, in bytes, of statically allocated threadgroup memory.
- [var requiredThreadsPerThreadgroup: MTLSize](./mtlcomputepipelinestate/requiredthreadsperthreadgroup.md)
### Checking imageblock attributes
- [func imageblockMemoryLength(forDimensions: MTLSize) -> Int](./mtlcomputepipelinestate/imageblockmemorylength%28fordimensions%29.md)
  Returns the length of reserved memory for an imageblock of a given size.
### Checking indirect command buffer support
- [var supportIndirectCommandBuffers: Bool](./mtlcomputepipelinestate/supportindirectcommandbuffers.md)
  A Boolean value that indicates whether the compute pipeline supports indirect command buffers.
### Checking shader validation
- [var shaderValidation: MTLShaderValidation](./mtlcomputepipelinestate/shadervalidation.md)
  The current state of shader validation for the pipeline.
### Checking argument bindings
- [var reflection: MTLComputePipelineReflection?](./mtlcomputepipelinestate/reflection.md)
  The compute pipeline’s reflection information, if available.
### Checking compute pass progress settings
- [var forwardProgressUsage: MTLForwardProgressUsage](./mtlcomputepipelinestate/forwardprogressusage.md)
  A forward progress strategy the framework applies to the pipeline.
- [func recommendedPersistentThreadgroupsPerGrid(forThreadsPerThreadgroup: MTLSize) -> Int](./mtlcomputepipelinestate/recommendedpersistentthreadgroupspergrid%28forthreadsperthreadgroup%29.md)
  Returns the number of threadgroups per grid that achieves the best throughput for a threads-per-threadgroup size.
### Creating function handles
- [func functionHandle(function: any MTLFunction) -> (any MTLFunctionHandle)?](./mtlcomputepipelinestate/functionhandle%28function%29-7d523.md)
  Creates a function handle for a visible function.
- [func functionHandle(function: any MTL4BinaryFunction) -> (any MTLFunctionHandle)?](./mtlcomputepipelinestate/functionhandle%28function%29-8spaa.md)
  Gets the function handle for a function this pipeline links at the binary level.
- [func functionHandle(withName: String) -> (any MTLFunctionHandle)?](./mtlcomputepipelinestate/functionhandle%28withname%29.md)
  Gets the function handle for a function this pipeline links at the Metal IR level by name.
### Adding visible functions
- [func makeComputePipelineStateWithAdditionalBinaryFunctions(functions: [any MTLFunction]) throws -> any MTLComputePipelineState](./mtlcomputepipelinestate/makecomputepipelinestatewithadditionalbinaryfunctions%28functions%29.md)
  Creates a new pipeline state object with additional callable functions.
- [func makeComputePipelineState(additionalBinaryFunctions: [any MTL4BinaryFunction]) throws -> any MTLComputePipelineState](./mtlcomputepipelinestate/makecomputepipelinestate%28additionalbinaryfunctions%29.md)
  Allocates a new compute pipeline state by adding binary functions to this pipeline state.
### Creating function tables
- [func makeVisibleFunctionTable(descriptor: MTLVisibleFunctionTableDescriptor) -> (any MTLVisibleFunctionTable)?](./mtlcomputepipelinestate/makevisiblefunctiontable%28descriptor%29.md)
  Creates a new visible function table.
- [func makeIntersectionFunctionTable(descriptor: MTLIntersectionFunctionTableDescriptor) -> (any MTLIntersectionFunctionTable)?](./mtlcomputepipelinestate/makeintersectionfunctiontable%28descriptor%29.md)
  Creates a new intersection function table.

## Relationships

### Inherits From
- [MTLAllocation](./mtlallocation.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Configuring a compute pipeline state
- [class MTL4ComputePipelineDescriptor](./mtl4computepipelinedescriptor.md)
  Describes a compute pipeline state.
- [class MTLComputePipelineDescriptor](./mtlcomputepipelinedescriptor.md)
  An instance describing the desired GPU state for a kernel call in a compute pass.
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

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlcomputepipelinestate)*