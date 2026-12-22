# init(cube:options:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Asynchronously creates an environment resource from a cube texture.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
@MainActor
@preconcurrency convenience init(cube cubeTexture: TextureResource, options: EnvironmentResource.CreateOptions) async throws
```

**Other overloads**:

```swift
@MainActor
@preconcurrency convenience init(cube cubeTexture: TextureResource, options: EnvironmentResource.CreateOptions) throws
```

## Discussion

RealityKit generates an environment resource from a skybox cube texture of the environment. The created environment shares the input skybox.

> **Note**: [`EnvironmentResource.CreateOptions.SamplingQuality.high`](./createoptions/samplingquality-swift.enum/high.md) and [`EnvironmentResource.CreateOptions.SamplingQuality.veryHigh`](./createoptions/samplingquality-swift.enum/veryhigh.md), along with [`astc(blockSize:quality:)`](../textureresource/compression/astc%28blocksize,quality%29.md) compression options, are only available in macOS. Use these options to write optimized scenes for all target platforms when exporting from macOS with [`write(to:)`](../entity/write%28to%29.md). Compression options also significantly reduce an environmental resource’s memory and disk usage.

```swift
// Use compression and high quality options to export optimized resources.
let cube = try TextureResource(
    cubeFromEquirectangular: image,
    quality: .high,
    options: TextureResource.CreateOptions(semantic: .color)
)

let options = EnvironmentResource.CreateOptions(
    samplingQuality: .high,
    specularCubeDimension: cube.width/2,
    compression: .astc(blockSize: .block4x4, quality: .high)
)

let environment = try EnvironmentResource(
    cube: cube,
    options: EnvironmentResource.CreateOptions(
        samplingQuality: .high,
        specularCubeDimension: cube.width/2,
        compression: .astc(blockSize: .block4x4, quality: .high)
    )
)

let lightEntity = Entity()
lightEntity.components.set(ImageBasedLightComponent(
    source: .single(environment)
))
...
```

> **Note**: If you request `.astc` compression and `cubeTexture` isn’t already compressed, RealityKit compresses it.

## Parameters

- `cubeTexture`: A skybox cube texture of type `.cubeType` with `.color` or `.hdrColor` semantics.
- `options`: A configuration for generating the environment resource.

## See Also

### Loading the resource
- [convenience init(named: String, in: Bundle?) async throws](./init%28named,in%29.md)
  Asynchronously loads an environment resource from a bundle.
- [convenience init(equirectangular: CGImage, withName: String?) async throws](./init%28equirectangular,withname%29-8o2v7.md)
  Asynchronously generates an environment resource from an equirectangular image.
- [convenience init(equirectangular: CGImage, withName: String?) throws](./init%28equirectangular,withname%29-8ctgr.md)
  Synchronously creates an environment resource from an equirectangular image.
- [convenience init(cube: TextureResource, options: EnvironmentResource.CreateOptions) throws](./init%28cube,options%29-5e5gr.md)
  Synchronously generates an environment resource from a cube texture resource.
- [static func load(named: String, in: Bundle?) throws -> EnvironmentResource](./load%28named,in%29.md)
  Synchronously loads an environment resource from a bundle.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/environmentresource/init(cube:options:)-9j9rn)*