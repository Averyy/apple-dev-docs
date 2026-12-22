# makeArgumentTable(descriptor:buffers:textures:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Creates an argument table that binds the provided buffer slices and textures.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func makeArgumentTable(descriptor: LowLevelArgumentTable.Descriptor, buffers: [LowLevelBufferSlice], textures: [LowLevelTextureResource]) throws -> LowLevelArgumentTable
```

## Return Value

A newly created [`LowLevelArgumentTable`](../lowlevelargumenttable.md).

## Discussion

The `descriptor` must match the `argumentTableDescriptor` of the corresponding material function. The counts and sizes of `buffers` and `textures` must match the slots declared in the descriptor.

> **Throws**: An error if the counts or sizes of `buffers` or `textures` do not match the descriptor, or if the underlying GPU allocation fails.

## Parameters

- `descriptor`: The argument table layout describing expected buffer and texture slots.
- `buffers`: The buffer slices to bind, in slot order.
- `textures`: The texture resources to bind, in slot order.

## See Also

### Creating resources
- [func makeBufferResource(descriptor: LowLevelBufferResource.Descriptor) throws -> LowLevelBufferResource](./makebufferresource%28descriptor%29.md)
  Creates a GPU-managed buffer resource from the given descriptor.
- [func makeTextureResource(descriptor: LowLevelTextureResource.Descriptor) throws -> LowLevelTextureResource](./maketextureresource%28descriptor%29.md)
  Creates a texture resource from the given descriptor.
- [func makeMeshResource(descriptor: LowLevelMeshResource.Descriptor) throws -> LowLevelMeshResource](./makemeshresource%28descriptor%29.md)
  Creates a mesh resource from the given descriptor.
- [func makeInstanceTransformResource(instanceCapacity: Int) throws -> LowLevelInstanceTransformResource](./makeinstancetransformresource%28instancecapacity%29.md)
  Creates a transform buffer resource for GPU instancing.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrendercontextstandalone/makeargumenttable(descriptor:buffers:textures:))*