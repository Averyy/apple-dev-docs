# validateAddingNode(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Validates that a node can be added to the graph without adding it, throwing a descriptive error if not.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func validateAddingNode(_ node: ShaderGraph.Node) throws
```

## Discussion

Use [`canAddNode(_:)`](./canaddnode%28_%29.md) instead when only a yes/no answer is needed.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shadergraph/validateaddingnode(_:))*