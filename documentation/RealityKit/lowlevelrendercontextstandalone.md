# LowLevelRenderContextStandalone

**Framework**: RealityKit  
**Kind**: class  
**Role**: Class

A standalone Metal-backed render context for creating low-level rendering resources.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final class LowLevelRenderContextStandalone
```

## Overview

`LowLevelRenderContextStandalone` is a concrete implementation of [`LowLevelRenderContext`](./lowlevelrendercontext.md), [`LowLevelRenderContextLighting`](./lowlevelrendercontextlighting.md), and [`LowLevelRenderContextShaderGraph`](./lowlevelrendercontextshadergraph.md). Create one using [`init(configuration:)`](./lowlevelrendercontextstandalone/init%28configuration%29.md) , or [`init(configuration:resources:)`](./lowlevelrendercontextstandalone/init%28configuration,resources%29.md) with a prepared [`LowLevelRenderContextStandalone.Resources`](./lowlevelrendercontextstandalone/resources.md) instance.

## Topics

### Creating a render context
- [init(configuration: LowLevelRenderContextStandalone.Configuration, resources: LowLevelRenderContextStandalone.Resources) throws](./lowlevelrendercontextstandalone/init%28configuration,resources%29.md)
  Creates a standalone render context using resources prepared ahead of time.
- [init(configuration: LowLevelRenderContextStandalone.Configuration) async throws](./lowlevelrendercontextstandalone/init%28configuration%29.md)
  Creates a standalone render context, asynchronously preparing required resources.
- [LowLevelRenderContextStandalone.Configuration](./lowlevelrendercontextstandalone/configuration.md)
  Configuration for creating a standalone render context backed by a Metal device.
- [LowLevelRenderContextStandalone.Resources](./lowlevelrendercontextstandalone/resources.md)
  Resources needed for a render context
- [var device: any MTLDevice](./lowlevelrendercontextstandalone/device.md)
  The Metal device that backs this render context.
### Creating resources
- [func makeBufferResource(descriptor: LowLevelBufferResource.Descriptor) throws -> LowLevelBufferResource](./lowlevelrendercontextstandalone/makebufferresource%28descriptor%29.md)
  Creates a GPU-managed buffer resource from the given descriptor.
- [func makeTextureResource(descriptor: LowLevelTextureResource.Descriptor) throws -> LowLevelTextureResource](./lowlevelrendercontextstandalone/maketextureresource%28descriptor%29.md)
  Creates a texture resource from the given descriptor.
- [func makeMeshResource(descriptor: LowLevelMeshResource.Descriptor) throws -> LowLevelMeshResource](./lowlevelrendercontextstandalone/makemeshresource%28descriptor%29.md)
  Creates a mesh resource from the given descriptor.
- [func makeInstanceTransformResource(instanceCapacity: Int) throws -> LowLevelInstanceTransformResource](./lowlevelrendercontextstandalone/makeinstancetransformresource%28instancecapacity%29.md)
  Creates a transform buffer resource for GPU instancing.
- [func makeArgumentTable(descriptor: LowLevelArgumentTable.Descriptor, buffers: [LowLevelBufferSlice], textures: [LowLevelTextureResource]) throws -> LowLevelArgumentTable](./lowlevelrendercontextstandalone/makeargumenttable%28descriptor,buffers,textures%29.md)
  Creates an argument table that binds the provided buffer slices and textures.
### Creating meshes
- [func makeMeshPart(resource: LowLevelMeshResource, indexOffset: Int, indexCount: Int, primitive: MTLPrimitiveType, windingOrder: MTLWinding, bounds: BoundingSphereBox) throws -> LowLevelMeshPart](./lowlevelrendercontextstandalone/makemeshpart%28resource,indexoffset,indexcount,primitive,windingorder,bounds%29.md)
  Creates a mesh part that selects a contiguous range of indices from a mesh resource.
- [func makeMeshInstance(meshPart: LowLevelMeshPart, pipeline: LowLevelRenderPipelineState, geometryArguments: LowLevelArgumentTable?, surfaceArguments: LowLevelArgumentTable?, lightingArguments: LowLevelArgumentTable?, transform: simd_float4x4, sortCategory: LowLevelMeshInstance.SortCategory) throws -> LowLevelMeshInstance](./lowlevelrendercontextstandalone/makemeshinstance%28meshpart,pipeline,geometryarguments,surfacearguments,lightingarguments,transform,sortcategory%29.md)
  Creates a drawable mesh instance pairing a mesh part with a compiled pipeline state and optional per-draw argument tables.
- [func makeMeshInstanceArray(renderTargets: LowLevelRenderTarget.DescriptorSet, count: Int) throws -> LowLevelMeshInstanceArray](./lowlevelrendercontextstandalone/makemeshinstancearray%28rendertargets,count%29.md)
  Creates a fixed-capacity ordered collection of mesh instances for the given render targets.
### Creating geometry modifiers
- [func makeDefaultGeometryModifier() -> sending LowLevelMaterialResource.GeometryModifier](./lowlevelrendercontextstandalone/makedefaultgeometrymodifier%28%29.md)
  Returns a pass-through geometry modifier that performs no vertex transformation.
### Synchronizing command buffers
- [func waitForCommandBuffer(any MTLCommandBuffer)](./lowlevelrendercontextstandalone/waitforcommandbuffer%28_%29.md)
  Adds a command buffer that the renderer should wait on before using resources for rendering.
### Creating lighting functions
- [func makeImageBasedLightingFunction() -> sending LowLevelMaterialResource.LightingFunction](./lowlevelrendercontextstandalone/makeimagebasedlightingfunction%28%29.md)
  Returns a lighting function using image-based lighting (IBL).
- [func makeUnlitLightingFunction() -> sending LowLevelMaterialResource.LightingFunction](./lowlevelrendercontextstandalone/makeunlitlightingfunction%28%29.md)
  Returns an unlit lighting function that emits the surface emissive color directly, without any lighting calculations.
### Default Implementations
- [LowLevelRenderContext Implementations](./lowlevelrendercontextstandalone/lowlevelrendercontext-implementations.md)
- [LowLevelRenderContextLighting Implementations](./lowlevelrendercontextstandalone/lowlevelrendercontextlighting-implementations.md)
- [LowLevelRenderContextShaderGraph Implementations](./lowlevelrendercontextstandalone/lowlevelrendercontextshadergraph-implementations.md)

## Relationships

### Conforms To
- [Copyable](../Swift/copyable.md)
- [Escapable](../Swift/escapable.md)
- [LowLevelRenderContext](./lowlevelrendercontext.md)
- [LowLevelRenderContextLighting](./lowlevelrendercontextlighting.md)
- [LowLevelRenderContextShaderGraph](./lowlevelrendercontextshadergraph.md)

## See Also

### Render contexts
- [class LowLevelRenderer](./lowlevelrenderer.md)
  A renderer that encodes draw calls for a collection of mesh instances into a Metal command buffer.
- [protocol LowLevelRenderContext](./lowlevelrendercontext.md)
  An entry point for creating rendering resources and compiling materials.
- [protocol LowLevelRenderContextLighting](./lowlevelrendercontextlighting.md)
  The interface for creating lighting functions for use in materials.
- [protocol LowLevelRenderContextShaderGraph](./lowlevelrendercontextshadergraph.md)
  The interface for creating Metal shader functions from a ShaderGraph.
- [struct LowLevelRenderContextError](./lowlevelrendercontexterror.md)
  An error thrown when binding or updating a low-level rendering resource fails.
- [struct LowLevelRendererError](./lowlevelrenderererror.md)
  An error thrown when creating or configuring a renderer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrendercontextstandalone)*