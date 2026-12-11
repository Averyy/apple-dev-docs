# semanticType

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The original type of this output.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
let semanticType: ShaderGraph.NodeDefinition.SemanticType?
```

## Discussion

Semantic types describe the type information from a standard, such as MaterialX 1.38. RealityKit converts this type information into a `ShaderGraph.DataType` on [`ShaderGraph.NodeLibrary`](../../nodelibrary.md) creation, which it can use for various type checking during ShaderGraphMaterial.Program compilation.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shadergraph/nodedefinition/output/semantictype)*