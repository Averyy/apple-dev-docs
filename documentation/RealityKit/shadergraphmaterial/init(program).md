# init(program:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Create a ShaderGraphMaterial with an already initialized Program. Use this method when you want to preload a library of shaders and create instances of them quickly and synchronously via ShaderGraphMaterials at runtime.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(program: ShaderGraphMaterial.Program)
```

## See Also

### Creating a material
- [init(materialXLabel: String, data: Data) async throws](./init%28materialxlabel,data%29.md)
  Loads a ShaderGraphMaterial from MaterialX data.
- [init(named: String, from: URL) async throws](./init%28named,from%29-52t12.md)
  Loads a ShaderGraphMaterial from a url.
- [init(named: String, from: Data) async throws](./init%28named,from%29-9qt59.md)
  Loads a ShaderGraphMaterial from a named material within a USD file.
- [init(named: String, from: String, in: Bundle?) async throws](./init%28named,from,in%29.md)
  Loads a ShaderGraphMaterial from a bundle.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shadergraphmaterial/init(program:))*