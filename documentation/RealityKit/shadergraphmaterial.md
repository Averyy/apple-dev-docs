# ShaderGraphMaterial

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

A material that comes from a shader graph in a Reality Composer Pro project, or a MaterialX shader.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 1.0+

## Declaration

```swift
struct ShaderGraphMaterial
```

## Overview

Use ShaderGraphMaterial when retrieving a shaders you build in Reality Composer Pro’s shader graph. The following code demonstrates retrieving the first material from an entity loaded from a Reality Composer Proj project and sets a new value for one of its named parameters:

```swift
if var modelComponent = entity.modelComponent {
    modelComponent.materials = modelComponent.materials.map {
        guard var material = $0 as? ShaderGraphMaterial else { return $0 }
        if material.parameterNames.contains(myMaterialParameterName) {
            do {
                try material.setParameter(name: myMaterialParameterName,
                                          value: .float(isPowered ? 1.0 : 0.0))
            } catch {
                // Handle error.
            }
        }
        return material
    }
    entity.modelComponent = modelComponent
}
```

In addition to creating instances of `ShaderGraphMaterial` from Reality Composer Pro’s shader graph, you can also create them directly from Material X shaders.

You can also load shader graph materials directly from `.reality` files:

```swift
let shader = try! await ShaderGraphMaterial(named: "/Root/Glass", from: "Scene.usda")
```

For more information on using custom parameters in a `ShaderGraphMaterial`,  see https://developer.apple.com/documentation/visionos/implementing-adjustable-material-in-visionos.

Create dynamic materials without Metal.

## Topics

### Shader Graph fundamentals
- [Reality Composer Pro](../RealityComposerPro/RealityComposerPro.md)
  Build, design, and orchestrate 3D content for your RealityKit apps.
- [protocol Material](./material.md)
  A type that describes the material aspects of a mesh, like color and texture.
- [struct MaterialParameterTypes](./materialparametertypes.md)
  A set of types that material parameters can use.
### Creating a material
- [init(materialXLabel: String, data: Data) async throws](./shadergraphmaterial/init%28materialxlabel,data%29.md)
  Loads a ShaderGraphMaterial from MaterialX data.
- [init(named: String, from: URL) async throws](./shadergraphmaterial/init%28named,from%29-52t12.md)
  Loads a ShaderGraphMaterial from a url.
- [init(named: String, from: Data) async throws](./shadergraphmaterial/init%28named,from%29-9qt59.md)
  Loads a ShaderGraphMaterial from a named material within a USD file.
- [init(named: String, from: String, in: Bundle?) async throws](./shadergraphmaterial/init%28named,from,in%29.md)
  Loads a ShaderGraphMaterial from a bundle.
- [init(program: ShaderGraphMaterial.Program)](./shadergraphmaterial/init%28program%29.md)
  Create a ShaderGraphMaterial with an already initialized Program. Use this method when you want to preload a library of shaders and create instances of them quickly and synchronously via ShaderGraphMaterials at runtime.
### Accessing the program
- [var program: ShaderGraphMaterial.Program](./shadergraphmaterial/program-swift.property.md)
- [ShaderGraphMaterial.Program](./shadergraphmaterial/program-swift.struct.md)
### Configuring rendering
- [var faceCulling: ShaderGraphMaterial.FaceCulling](./shadergraphmaterial/faceculling-swift.property.md)
  A process in which the system specifies polygons to remove before rendering a mesh using this material.
- [var triangleFillMode: ShaderGraphMaterial.TriangleFillMode](./shadergraphmaterial/trianglefillmode-swift.property.md)
  The object that controls how RealityKit draws triangles.
- [var readsDepth: Bool](./shadergraphmaterial/readsdepth.md)
  A boolean value that determines whether this material performs the depth test by reading RealityKit’s depth buffer.
- [var writesDepth: Bool](./shadergraphmaterial/writesdepth.md)
  A boolean value that determines whether this material writes its depth into RealityKit’s depth buffer.
### Working with parameters
- [var parameterNames: [String]](./shadergraphmaterial/parameternames.md)
- [func getParameter(handle: MaterialParameters.Handle) -> MaterialParameters.Value?](./shadergraphmaterial/getparameter%28handle%29.md)
- [func getParameter(name: String) -> MaterialParameters.Value?](./shadergraphmaterial/getparameter%28name%29.md)
- [func setParameter(handle: MaterialParameters.Handle, value: MaterialParameters.Value) throws](./shadergraphmaterial/setparameter%28handle,value%29.md)
- [func setParameter(name: String, value: MaterialParameters.Value) throws](./shadergraphmaterial/setparameter%28name,value%29.md)
- [static func parameterHandle(name: String) -> MaterialParameters.Handle](./shadergraphmaterial/parameterhandle%28name%29.md)
### Handling errors
- [ShaderGraphMaterial.Error](./shadergraphmaterial/error.md)
- [ShaderGraphMaterial.LoadError](./shadergraphmaterial/loaderror.md)
### Initializers
- [init(named:from:)](./shadergraphmaterial/init%28named,from%29.md)
  Loads a ShaderGraphMaterial from a named material within a USD file.
### Type Aliases
- [ShaderGraphMaterial.FaceCulling](./shadergraphmaterial/faceculling-swift.typealias.md)
  An alias for the cull mode object that’s appropriate for this material class.
- [ShaderGraphMaterial.TriangleFillMode](./shadergraphmaterial/trianglefillmode-swift.typealias.md)
  An alias for the triangle fill mode object that’s appropriate for this material class.

## Relationships

### Conforms To
- [Material](./material.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Shaders
- [Implementing adjustable material](../visionOS/implementing-adjustable-material-in-visionos.md)
  Update the adjustable parameters of a 3D model in visionOS.
- [Displaying a stereoscopic image](../visionOS/displaying-a-stereoscopic-image-in-visionos.md)
  Build a stereoscopic image by applying textures to the left and right eye in a shader graph material.
- [ShaderGraphMaterial.FaceCulling](./shadergraphmaterial/faceculling-swift.typealias.md)
  An alias for the cull mode object that’s appropriate for this material class.
- [ShaderGraphMaterial.TriangleFillMode](./shadergraphmaterial/trianglefillmode-swift.typealias.md)
  An alias for the triangle fill mode object that’s appropriate for this material class.
- [class ShaderGraph](./shadergraph.md)
  A graph of connected nodes that defines a shader, which you can build and edit in code.
- [Modifying RealityKit rendering using custom materials](./modifying-realitykit-rendering-using-custom-materials.md)
  Write Metal shader functions to implement custom rendering effects.
- [struct CustomMaterial](./custommaterial.md)
  A material that works with custom Metal shader functions.
- [CustomMaterial.SurfaceShader](./custommaterial/surfaceshader.md)
  The custom material’s surface shader function.
- [CustomMaterial.GeometryModifier](./custommaterial/geometrymodifier.md)
  The custom material’s optional shader function that can manipulate an entity’s vertex data.
- [protocol MaterialFunction](./materialfunction.md)
  The abstract superclass for objects representing compute functions for RealityKit custom materials .
- [CustomMaterial.Program](./custommaterial/program-swift.class.md)
  An object that represents the backing shader compilation required for custom materials.
- [CustomMaterial.Program.Descriptor](./custommaterial/program-swift.class/descriptor-swift.struct.md)
  An object that specifies all parameters necessary to initialize `CustomMaterial` programs
- [enum CustomShaderStage](./customshaderstage.md)
  The shader stages of a custom material, which run your own geometry modifier or surface shader code.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shadergraphmaterial)*