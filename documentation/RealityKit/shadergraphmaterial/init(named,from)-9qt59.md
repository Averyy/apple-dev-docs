# init(named:from:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Loads a ShaderGraphMaterial from a named material within a USD file.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 1.0+

## Declaration

```swift
init(named name: String, from data: Data) async throws
```

**Other overloads**:

```swift
init(named name: String, from url: URL) async throws
```

## Return Value

A ShaderGraphMaterial object from the file with the name specified.

## Discussion

Supported file formats are USD (.usd, .usda, .usdc, .usdz)

## Parameters

- `name`: The name of the ShaderGraphMaterial within the USD file.
- `data`: A data object containing USD file data

## See Also

### Creating a material
- [init(materialXLabel: String, data: Data) async throws](./init%28materialxlabel,data%29.md)
  Loads a ShaderGraphMaterial from MaterialX data.
- [init(named: String, from: URL) async throws](./init%28named,from%29-52t12.md)
  Loads a ShaderGraphMaterial from a url.
- [init(named: String, from: String, in: Bundle?) async throws](./init%28named,from,in%29.md)
  Loads a ShaderGraphMaterial from a bundle.
- [init(program: ShaderGraphMaterial.Program)](./init%28program%29.md)
  Create a ShaderGraphMaterial with an already initialized Program. Use this method when you want to preload a library of shaders and create instances of them quickly and synchronously via ShaderGraphMaterials at runtime.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shadergraphmaterial/init(named:from:)-9qt59)*