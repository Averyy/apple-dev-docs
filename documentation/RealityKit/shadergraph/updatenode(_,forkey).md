# updateNode(_:forKey:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Replaces the node stored under the given name.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func updateNode(_ node: ShaderGraph.Node, forKey name: String) throws
```

## Discussion

Any existing edges referencing `name` are preserved and will refer to the updated node.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/shadergraph/updatenode(_:forkey:))*