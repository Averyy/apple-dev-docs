# init(cubeFromImage:named:options:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Asynchronously creates a cube texture resource from a 2D image of cube faces.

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
@preconcurrency convenience init(cubeFromImage cgImage: CGImage, named resourceName: String? = nil, options: TextureResource.CreateOptions) async throws
```

**Other overloads**:

```swift
@MainActor
@preconcurrency convenience init(cubeFromImage cgImage: CGImage, named resourceName: String? = nil, options: TextureResource.CreateOptions) throws
```

## Discussion

RealityKit extracts the cube faces from the source 2D image using a convention based on its aspect ratio, which needs to be one of the following:

- If `height == 6 * width`, RealityKit treats the source image as a vertical strip of the cube faces, containing [+X, -X, +Y, -Y, +Z, -Z]  from top to bottom:

![A cube source image showing the expected cube face’s orientation for a vertical strip](https://developer.apple.com/tutorials/images/com.apple.RealityKit/textureresource-cube-vstrip-orientation.jpg)

- If `6 * height == width`, RealityKit treats the source image as a horizontal strip of the cube faces, containing [+X, -X, +Y, -Y, +Z, -Z] from left to right:

![A cube source image showing the expected cube face’s orientation for a vertical strip](https://developer.apple.com/tutorials/images/com.apple.RealityKit/textureresource-cube-hstrip-orientation.jpg)

- If `height / 3 == width / 4`, RealityKit treats the source image as a cross layout of the cube faces as follows:

```
    [+Y]
[+X][-Z][-X][+Z]
    [-Y]
```

![A cube source image showing the expected cube face’s orientation and layout for a cross](https://developer.apple.com/tutorials/images/com.apple.RealityKit/textureresource-cube-cross-orientation.jpg)

Use the resulting texture to create an [`EnvironmentResource`](../environmentresource.md), or assign it to a material in Reality Composer Pro that requires a cube texture type.

```swift
if let source = CGImageSourceCreateWithURL(url as CFURL, nil),
    let image = CGImageSourceCreateImageAtIndex(source, 0, nil) {

    // Create a cube texture from the image.
    let cube = try await TextureResource(
        cubeFromImage: image, options: TextureResource.CreateOptions(semantic: .hdrColor))

    // Create an environment resource from the cube texture.
    let environment = try await EnvironmentResource(
        cube: cube, options: EnvironmentResource.CreateOptions())

    await MainActor.run {
        // Assign the environment to an image-based light component.
        let lightEntity = Entity()
        lightEntity.components.set(
            ImageBasedLightComponent(source: .single(environment)))
        ...
    }
}
```

## Parameters

- `cgImage`: The source image.
- `resourceName`: A unique name for syncing the texture resource across the network. The name is empty if you don’t include one.
- `options`: A configuration for generating the texture.

## See Also

### Creating a cube texture resource
- [TextureResource.DimensionsCube](./dimensionscube.md)
  The dimensions of the cube texture.
- [convenience(cubeFromEquirectangular:named:quality:faceSize:options:)](./init%28cubefromequirectangular,named,quality,facesize,options%29.md)
  Asynchronously creates a cube texture resource from an equirectangular image.
- [static cube(slices:named:options:)](./cube%28slices,named,options%29.md)
  Asynchronously creates a cube texture resource from face images.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/textureresource/init(cubefromimage:named:options:))*