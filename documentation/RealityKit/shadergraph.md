# ShaderGraph

**Framework**: RealityKit  
**Kind**: class  
**Role**: Class

A graph of connected nodes that defines a shader, which you can build and edit in code.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final class ShaderGraph
```

## Topics

### Classes
- [ShaderGraph.NodeLibrary](./shadergraph/nodelibrary.md)
  A catalog of node definitions supported by RealityKit.
### Structures
- [ShaderGraph.Edge](./shadergraph/edge.md)
  Represents a connection between two nodes in a shader graph.
- [ShaderGraph.Node](./shadergraph/node.md)
- [ShaderGraph.NodeDefinition](./shadergraph/nodedefinition.md)
  A description of a node type supported by RealityKit, including its inputs, outputs, and platform availability.
### Initializers
- [convenience init(from: Data) throws](./shadergraph/init%28from%29.md)
  Creates a graph from data previously produced by [`encode()`](./shadergraph/encode%28%29.md).
- [init(named: String, inputs: [ShaderGraph.NodeDefinition.Input], outputs: [ShaderGraph.NodeDefinition.Output]) throws](./shadergraph/init%28named,inputs,outputs%29.md)
  Creates a shader graph with the given name, inputs, and outputs.
- [init(named: String, inputs: [ShaderGraph.NodeDefinition.Input], outputs: [ShaderGraph.NodeDefinition.Output], nodeLibrary: ShaderGraph.NodeLibrary) throws](./shadergraph/init%28named,inputs,outputs,nodelibrary%29.md)
  Creates a shader graph with the given name, inputs, and outputs.
### Instance Properties
- [var arguments: ShaderGraph.Node](./shadergraph/arguments.md)
  The virtual node representing this graph’s inputs.
- [var edges: [ShaderGraph.Edge]](./shadergraph/edges.md)
- [var functionConstantInputs: [String]](./shadergraph/functionconstantinputs.md)
  The names of graph inputs whose values are baked in at program compilation time.
- [var inputs: [ShaderGraph.NodeDefinition.Input]](./shadergraph/inputs.md)
  The declared input ports of this graph.
- [var nodes: [String : ShaderGraph.Node]](./shadergraph/nodes.md)
  All nodes in the graph, keyed by node name.
- [var outputs: [ShaderGraph.NodeDefinition.Output]](./shadergraph/outputs.md)
  The declared output ports of this graph.
- [var primvarMappings: [String : ShaderGraph.TextureCoordinate]](./shadergraph/primvarmappings.md)
  Maps primvar names used in this graph to texture coordinate channels.
- [var results: ShaderGraph.Node](./shadergraph/results.md)
  The virtual node representing this graph’s outputs.
### Instance Methods
- [func addConstant(ShaderGraph.Value) throws -> String](./shadergraph/addconstant%28_%29.md)
- [func addConstant(ShaderGraph.Value, named: String) throws -> String](./shadergraph/addconstant%28_,named%29.md)
- [func addEdge(ShaderGraph.Edge) throws](./shadergraph/addedge%28_%29.md)
  Adds an edge to the graph.
- [func addNode(ShaderGraph.Node) throws -> String](./shadergraph/addnode%28_%29.md)
  Adds a node to the graph and returns its name.
- [func canAddEdge(ShaderGraph.Edge) -> Bool](./shadergraph/canaddedge%28_%29.md)
  Returns whether an edge can be added to the graph.
- [func canAddNode(ShaderGraph.Node) -> Bool](./shadergraph/canaddnode%28_%29.md)
  Returns whether a node can be added to the graph.
- [func connect(_:outputPort:to:inputPort:)](./shadergraph/connect%28_,outputport,to,inputport%29.md)
  Connect a node with a given output, to a node with a given input. If outputPort is nil, the first output on outputNode is used.
- [func containsEdge(ShaderGraph.Edge) -> Bool](./shadergraph/containsedge%28_%29.md)
  Returns whether the graph contains an edge equal to the given edge.
- [func encode() throws -> Data](./shadergraph/encode%28%29.md)
  Encodes the graph into a binary representation.
- [func removeEdge(ShaderGraph.Edge) throws](./shadergraph/removeedge%28_%29.md)
  Removes an edge from the graph.
- [func removeNode(String) throws](./shadergraph/removenode%28_%29.md)
- [func replace(nodes: [String : ShaderGraph.Node], edges: [ShaderGraph.Edge]) throws](./shadergraph/replace%28nodes,edges%29.md)
  Replaces all nodes and edges in the graph.
- [func updateNode(ShaderGraph.Node, forKey: String) throws](./shadergraph/updatenode%28_,forkey%29.md)
  Replaces the node stored under the given name.
- [func validate() -> Bool](./shadergraph/validate%28%29.md)
  Checks whether the graph is well-formed without producing a Metal library.
- [func validateAddingEdge(ShaderGraph.Edge) throws](./shadergraph/validateaddingedge%28_%29.md)
  Validates that an edge can be added to the graph without adding it, throwing a descriptive error if not.
- [func validateAddingNode(ShaderGraph.Node) throws](./shadergraph/validateaddingnode%28_%29.md)
  Validates that a node can be added to the graph without adding it, throwing a descriptive error if not.
### Subscripts
- [subscript(String) -> ShaderGraph.Node?](./shadergraph/subscript%28_%29.md)
### Type Aliases
- [ShaderGraph.EdgeError](./shadergraph/edgeerror.md)
- [ShaderGraph.EdgeType](./shadergraph/edgetype.md)
- [ShaderGraph.NodeError](./shadergraph/nodeerror.md)
- [ShaderGraph.NodeKey](./shadergraph/nodekey.md)
- [ShaderGraph.NodeType](./shadergraph/nodetype.md)
### Enumerations
- [ShaderGraph.DataType](./shadergraph/datatype.md)
- [ShaderGraph.TextureCoordinate](./shadergraph/texturecoordinate.md)
- [ShaderGraph.Value](./shadergraph/value.md)

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)

## See Also

### Shaders
- [Implementing adjustable material](../visionOS/implementing-adjustable-material-in-visionos.md)
  Update the adjustable parameters of a 3D model in visionOS.
- [Displaying a stereoscopic image](../visionOS/displaying-a-stereoscopic-image-in-visionos.md)
  Build a stereoscopic image by applying textures to the left and right eye in a shader graph material.
- [struct ShaderGraphMaterial](./shadergraphmaterial.md)
  A material that comes from a shader graph in a Reality Composer Pro project, or a MaterialX shader.
- [ShaderGraphMaterial.FaceCulling](./shadergraphmaterial/faceculling-swift.typealias.md)
  An alias for the cull mode object that’s appropriate for this material class.
- [ShaderGraphMaterial.TriangleFillMode](./shadergraphmaterial/trianglefillmode-swift.typealias.md)
  An alias for the triangle fill mode object that’s appropriate for this material class.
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

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shadergraph)*