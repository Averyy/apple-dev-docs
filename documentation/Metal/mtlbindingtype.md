# MTLBindingType

**Framework**: Metal  
**Kind**: enum  
**Role**: Enumeration

The kinds of resources that you bind to a shader function or pipeline.

**Availability**:
- iOS 14.0+
- iPadOS 14.0+
- Mac Catalyst 14.0+
- macOS 11.0+
- tvOS 14.0+
- visionOS 1.0+

## Declaration

```swift
enum MTLBindingType
```

```c
enum MTLBindingType : NSInteger;
```

## Topics

### Resource bindings
- [MTLBindingType.buffer](./mtlbindingtype/buffer.md)
  A binding point for a buffer.
- [MTLBindingType.threadgroupMemory](./mtlbindingtype/threadgroupmemory.md)
  A binding point for threadgroup memory.
- [MTLBindingType.texture](./mtlbindingtype/texture.md)
  A binding point for a texture.
- [MTLBindingType.sampler](./mtlbindingtype/sampler.md)
  A binding point for a sampler.
- [MTLBindingType.imageblock](./mtlbindingtype/imageblock.md)
  A binding point for an imageblock.
- [MTLBindingType.imageblockData](./mtlbindingtype/imageblockdata.md)
  A binding point for imageblock data.
### Function table bindings
- [MTLBindingType.visibleFunctionTable](./mtlbindingtype/visiblefunctiontable.md)
  A binding point for a visible function table.
- [MTLBindingType.intersectionFunctionTable](./mtlbindingtype/intersectionfunctiontable.md)
  A binding point for an intersection function table.
### Ray-tracing acceleration structures
- [MTLBindingType.primitiveAccelerationStructure](./mtlbindingtype/primitiveaccelerationstructure.md)
  A binding point for a primitive acceleration structure.
- [MTLBindingType.instanceAccelerationStructure](./mtlbindingtype/instanceaccelerationstructure.md)
  A binding point for an instance acceleration structure.
### Mesh and machine-learning bindings
- [MTLBindingType.objectPayload](./mtlbindingtype/objectpayload.md)
  A binding point for an object payload.
- [MTLBindingType.tensor](./mtlbindingtype/tensor.md)
  A binding point for a tensor.
### Initializers
- [init?(rawValue: Int)](./mtlbindingtype/init%28rawvalue%29.md)

## Relationships

### Conforms To
- [BitwiseCopyable](../Swift/bitwisecopyable.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [RawRepresentable](../Swift/rawrepresentable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Introspection data
- [class MTLComputePipelineReflection](./mtlcomputepipelinereflection.md)
  Information about the arguments of a compute function.
- [typealias MTLAutoreleasedComputePipelineReflection](./mtlautoreleasedcomputepipelinereflection.md)
  A convenience type alias for an autoreleased compute pipeline reflection object.
- [class MTLRenderPipelineReflection](./mtlrenderpipelinereflection.md)
  Information about the arguments of a graphics function.
- [typealias MTLAutoreleasedRenderPipelineReflection](./mtlautoreleasedrenderpipelinereflection.md)
  A convenience type alias for an autoreleased pipeline reflection instance.
- [protocol MTLBinding](./mtlbinding.md)
  Properties that all bindings share.
- [enum MTLBindingAccess](./mtlbindingaccess.md)
- [protocol MTLBufferBinding](./mtlbufferbinding.md)
  A description of a buffer that a shader function uses.
- [protocol MTLTextureBinding](./mtltexturebinding.md)
  A description of a texture that a shader function uses.
- [protocol MTLThreadgroupBinding](./mtlthreadgroupbinding.md)
  A description of threadgroup memory that a shader function uses.
- [protocol MTLObjectPayloadBinding](./mtlobjectpayloadbinding.md)
  A description of the payload that an object function passes to a mesh function.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlbindingtype)*