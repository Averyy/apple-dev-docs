# makeInstanceTransformResource(instanceCapacity:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Creates a transform buffer resource for GPU instancing.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func makeInstanceTransformResource(instanceCapacity: Int) throws -> LowLevelInstanceTransformResource
```

## Return Value

A newly created [`LowLevelInstanceTransformResource`](../lowlevelinstancetransformresource.md).

## Discussion

The buffer stores up to `instanceCapacity` model-to-local transforms as `float4x4` values. Assign the result to a [`LowLevelMeshInstance`](../lowlevelmeshinstance.md) via [`setInstanceTransforms(_:)`](../lowlevelmeshinstance/setinstancetransforms%28_%29.md) to enable GPU instancing.

> **Throws**: An error if the allocation fails.

## Parameters

- `instanceCapacity`: The maximum number of instances the buffer holds.

## See Also

### Creating resources
- [func makeBufferResource(descriptor: LowLevelBufferResource.Descriptor) throws -> LowLevelBufferResource](./makebufferresource%28descriptor%29.md)
  Creates a GPU-managed buffer resource from the given descriptor.
- [func makeTextureResource(descriptor: LowLevelTextureResource.Descriptor) throws -> LowLevelTextureResource](./maketextureresource%28descriptor%29.md)
  Creates a texture resource from the given descriptor.
- [func makeMeshResource(descriptor: LowLevelMeshResource.Descriptor) throws -> LowLevelMeshResource](./makemeshresource%28descriptor%29.md)
  Creates a mesh resource from the given descriptor.
- [func makeArgumentTable(descriptor: LowLevelArgumentTable.Descriptor, buffers: [LowLevelBufferSlice], textures: [LowLevelTextureResource]) throws -> LowLevelArgumentTable](./makeargumenttable%28descriptor,buffers,textures%29.md)
  Creates an argument table that binds the provided buffer slices and textures.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrendercontextstandalone/makeinstancetransformresource(instancecapacity:))*