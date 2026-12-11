# nodes

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

All nodes in the graph, keyed by node name.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final var nodes: [String : ShaderGraph.Node] { get }
```

## Discussion

Includes the virtual [`arguments`](./arguments.md) and [`results`](./results.md) nodes.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shadergraph/nodes)*