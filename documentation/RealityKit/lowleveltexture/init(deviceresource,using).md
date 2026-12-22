# init(deviceResource:using:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a low-level texture from an existing [`LowLevelDeviceResource`](../lowleveldeviceresource.md) created and managed by the application.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
@MainActor
convenience init(deviceResource: LowLevelDeviceResource, using commandBuffer: (any MTLCommandBuffer)? = nil) throws
```

## Parameters

- `deviceResource`: The underlying texture this object should refer to.
- `commandBuffer`: The [`MTLCommandBuffer`](../../Metal/mtlcommandbuffer.md) you intend to use for texture modifications. RealityKit waits for the command buffer to complete before utilizing the texture for rendering.

## See Also

### Creating a texture
- [init(descriptor: LowLevelTexture.Descriptor) throws](./init%28descriptor%29.md)
  Creates a low-level texture from a descriptor.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowleveltexture/init(deviceresource:using:))*