# arguments

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The virtual node representing this graph’s inputs.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final var arguments: ShaderGraph.Node { get }
```

## Discussion

Connect edges from this node to internal nodes to route graph-level input values into the graph. Its output ports correspond to the [`inputs`](./inputs.md) declared on this graph.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shadergraph/arguments)*