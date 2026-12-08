# MTLThreadgroupBinding

**Framework**: Metal  
**Kind**: protocol  
**Role**: Protocol

A description of threadgroup memory that a shader function uses.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
protocol MTLThreadgroupBinding : MTLBinding
```

```objc
@protocol MTLThreadgroupBinding <MTLBinding>
```

## Overview

Metal returns an object of this type when the [`type`](./mtlbinding/type.md) property is [`MTLBindingType.threadgroupMemory`](./mtlbindingtype/threadgroupmemory.md).

## Topics

### Inspecting the threadgroup memory layout
- [var threadgroupMemoryAlignment: Int](./mtlthreadgroupbinding/threadgroupmemoryalignment.md)
  The alignment, in bytes, of each element in threadgroup memory.
- [var threadgroupMemoryDataSize: Int](./mtlthreadgroupbinding/threadgroupmemorydatasize.md)
  The size, in bytes, of each element in threadgroup memory.

## Relationships

### Inherits From
- [MTLBinding](./mtlbinding.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)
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
- [enum MTLBindingType](./mtlbindingtype.md)
  The kinds of resources that you bind to a shader function or pipeline.
- [protocol MTLBinding](./mtlbinding.md)
  Properties that all bindings share.
- [enum MTLBindingAccess](./mtlbindingaccess.md)
- [protocol MTLBufferBinding](./mtlbufferbinding.md)
  A description of a buffer that a shader function uses.
- [protocol MTLTextureBinding](./mtltexturebinding.md)
  A description of a texture that a shader function uses.
- [protocol MTLObjectPayloadBinding](./mtlobjectpayloadbinding.md)
  A description of the payload that an object function passes to a mesh function.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlthreadgroupbinding)*