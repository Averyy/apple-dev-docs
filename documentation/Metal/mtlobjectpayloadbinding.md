# MTLObjectPayloadBinding

**Framework**: Metal  
**Kind**: protocol  
**Role**: Protocol

A description of the payload that an object function passes to a mesh function.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
protocol MTLObjectPayloadBinding : MTLBinding
```

```objc
@protocol MTLObjectPayloadBinding <MTLBinding>
```

## Overview

Metal returns an object of this type when the [`type`](./mtlbinding/type.md) property is [`MTLBindingType.objectPayload`](./mtlbindingtype/objectpayload.md).

The payload appears in [`objectBindings`](./mtlrenderpipelinereflection/objectbindings.md) with read-write access when the object function writes into it. The payload appears in [`meshBindings`](./mtlrenderpipelinereflection/meshbindings.md) with read-only access when the mesh function reads from it. The [`index`](./mtlbinding/index.md) property has no meaning for this binding.

## Topics

### Inspecting the payload layout
- [var objectPayloadAlignment: Int](./mtlobjectpayloadbinding/objectpayloadalignment.md)
  The alignment, in bytes, of the payload type.
- [var objectPayloadDataSize: Int](./mtlobjectpayloadbinding/objectpayloaddatasize.md)
  The size, in bytes, of the payload type as the shader declares it.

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
- [protocol MTLThreadgroupBinding](./mtlthreadgroupbinding.md)
  A description of threadgroup memory that a shader function uses.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlobjectpayloadbinding)*