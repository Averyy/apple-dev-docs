# MTLBinding

**Framework**: Metal  
**Kind**: protocol  
**Role**: Protocol

Properties that all bindings share.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
protocol MTLBinding : NSObjectProtocol, Sendable
```

```objc
@protocol MTLBinding <NSObject>
```

## Overview

A description of one resource that a shader function uses, such as a buffer, texture, or sampler.

To get binding objects for a pipeline state, request binding information when you create the pipeline state:

- For a Metal 3 pipeline state, use [`bindingInfo`](./mtlpipelineoption/bindinginfo.md).
- For a Metal 4 pipeline state, include [`bindingInfo`](./mtl4shaderreflection/bindinginfo.md) in an instance of [`shaderReflection`](./mtl4pipelineoptions/shaderreflection.md).

Then read the bindings from the pipeline reflection object, such as [`bindings`](./mtlcomputepipelinereflection/bindings.md) or [`vertexBindings`](./mtlrenderpipelinereflection/vertexbindings.md).

You obtain the binding objects for a function in a Metal library by calling [`reflection(functionName:)`](./mtllibrary/reflection%28functionname%29.md) to get its reflection data, and accessing its [`bindings`](./mtlfunctionreflection/bindings.md) property.

Some kinds of bindings provide more information through a more specific protocol, such as [`MTLBufferBinding`](./mtlbufferbinding.md) or [`MTLTextureBinding`](./mtltexturebinding.md). To read that information, check the [`type`](./mtlbinding/type.md) property first. Then cast the binding to the protocol for that kind.

## Topics

### Identifying the binding
- [var name: String](./mtlbinding/name.md)
  The name that identifies the resource.
- [var type: MTLBindingType](./mtlbinding/type.md)
  The kind of resource that the binding describes.
- [var index: Int](./mtlbinding/index.md)
  The index that identifies where the resource binds.
### Inspecting access and usage
- [var access: MTLBindingAccess](./mtlbinding/access.md)
  The read and write access that the function has to the resource.
- [var isUsed: Bool](./mtlbinding/isused.md)
  A Boolean value that indicates whether the function code uses the binding.
- [var isArgument: Bool](./mtlbinding/isargument.md)
  A Boolean value that indicates whether the binding is a parameter of the function.

## Relationships

### Inherits From
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)
### Inherited By
- [MTLBufferBinding](./mtlbufferbinding.md)
- [MTLObjectPayloadBinding](./mtlobjectpayloadbinding.md)
- [MTLTensorBinding](./mtltensorbinding.md)
- [MTLTextureBinding](./mtltexturebinding.md)
- [MTLThreadgroupBinding](./mtlthreadgroupbinding.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlbinding)*