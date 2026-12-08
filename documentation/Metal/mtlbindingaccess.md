# MTLBindingAccess

**Framework**: Metal  
**Kind**: enum  
**Role**: Enumeration

**Availability**:
- iOS
- iPadOS
- Mac Catalyst
- macOS
- tvOS
- visionOS

## Declaration

```swift
enum MTLBindingAccess
```

```c
enum MTLBindingAccess : NSUInteger;
```

## Topics

### Access modes
- [MTLBindingAccess.readOnly](./mtlbindingaccess/readonly.md)
- [MTLBindingAccess.readWrite](./mtlbindingaccess/readwrite.md)
- [MTLBindingAccess.writeOnly](./mtlbindingaccess/writeonly.md)
### Initializers
- [init?(rawValue: UInt)](./mtlbindingaccess/init%28rawvalue%29.md)
### Deprecated access modes
- [MTLArgumentAccessReadOnly](./mtlbindingaccess/mtlargumentaccessreadonly.md)
  The function can only read its argument data.
- [MTLArgumentAccessReadWrite](./mtlbindingaccess/mtlargumentaccessreadwrite.md)
  The function can either read or write its argument data.
- [MTLArgumentAccessWriteOnly](./mtlbindingaccess/mtlargumentaccesswriteonly.md)
  The function can only write its argument data.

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
- [enum MTLBindingType](./mtlbindingtype.md)
  The kinds of resources that you bind to a shader function or pipeline.
- [protocol MTLBinding](./mtlbinding.md)
  Properties that all bindings share.
- [protocol MTLBufferBinding](./mtlbufferbinding.md)
  A description of a buffer that a shader function uses.
- [protocol MTLTextureBinding](./mtltexturebinding.md)
  A description of a texture that a shader function uses.
- [protocol MTLThreadgroupBinding](./mtlthreadgroupbinding.md)
  A description of threadgroup memory that a shader function uses.
- [protocol MTLObjectPayloadBinding](./mtlobjectpayloadbinding.md)
  A description of the payload that an object function passes to a mesh function.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlbindingaccess)*