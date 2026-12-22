# init(symmetricEdgeInset:falloff:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Initializes both [`positiveEdgeInset`](./positiveedgeinset.md) and [`negativeEdgeInset`](./negativeedgeinset.md) with the same symmetric value.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(symmetricEdgeInset: SIMD3<Float> = .zero, falloff: ClippingComponent.FeatheredEdge.Falloff = .linear)
```

## See Also

### Creating a feathered edge
- [static var none: ClippingComponent.FeatheredEdge](./none.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clippingcomponent/featherededge-swift.struct/init(symmetricedgeinset:falloff:))*