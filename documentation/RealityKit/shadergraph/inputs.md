# inputs

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The declared input ports of this graph.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final var inputs: [ShaderGraph.NodeDefinition.Input] { get }
```

## Discussion

These ports are exposed as outputs on the [`arguments`](./arguments.md) node. Initial values for each input must be supplied when creating a [`ShaderGraphMaterial.Program`](../shadergraphmaterial/program-swift.struct.md), and can be updated at runtime via `ShaderGraphMaterial/setParameter(_:value:)`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shadergraph/inputs)*