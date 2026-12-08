# MTLComputePipelineReflection

**Framework**: Metal  
**Kind**: class  
**Role**: Class

Information about the arguments of a compute function.

**Availability**:
- iOS 8.0+
- iPadOS 8.0+
- Mac Catalyst 13.1+
- macOS 10.11+
- tvOS
- visionOS 1.0+

## Declaration

```swift
class MTLComputePipelineReflection
```

```objc
@interface MTLComputePipelineReflection : NSObject
```

## Overview

An [`MTLComputePipelineReflection`](./mtlcomputepipelinereflection.md) object provides access to the arguments of the compute function used in an [`MTLComputePipelineState`](./mtlcomputepipelinestate.md) object. An [`MTLComputePipelineReflection`](./mtlcomputepipelinereflection.md) object can be created along with an [`MTLComputePipelineState`](./mtlcomputepipelinestate.md) object. Don’t create an [`MTLComputePipelineReflection`](./mtlcomputepipelinereflection.md) object directly. Instead, call either the [`makeComputePipelineState(function:options:reflection:)`](./mtldevice/makecomputepipelinestate%28function,options,reflection%29.md) or [`makeComputePipelineState(function:options:completionHandler:)`](./mtldevice/makecomputepipelinestate%28function,options,completionhandler%29.md) method of [`MTLDevice`](./mtldevice.md) to create both an [`MTLComputePipelineState`](./mtlcomputepipelinestate.md) object and an [`MTLComputePipelineReflection`](./mtlcomputepipelinereflection.md) object.

[`MTLComputePipelineReflection`](./mtlcomputepipelinereflection.md) objects can use a significant amount of memory; release any strong references to them after you finish creating pipeline objects.

## Topics

### Obtaining the arguments of the compute function
- [var arguments: [MTLArgument]](./mtlcomputepipelinereflection/arguments.md)
  An array of instances that describe the arguments of a compute function.
### Instance Properties
- [var bindings: [any MTLBinding]](./mtlcomputepipelinereflection/bindings.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Introspection data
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
- [protocol MTLObjectPayloadBinding](./mtlobjectpayloadbinding.md)
  A description of the payload that an object function passes to a mesh function.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlcomputepipelinereflection)*