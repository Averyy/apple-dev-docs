# init(asset:content:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

**Availability**:
- visionOS 26.0+

## Declaration

```swift
nonisolated
init<Model>(asset: Model3DAsset, @ViewBuilder content: @escaping (ResolvedModel3D) -> Model) where Content == Model3DPlaceholderContent<Model, EmptyView>, Model : View
```

Available when `Content` conforms to `View`.

## See Also

### Loading a model asset
- [init(asset: Model3DAsset)](./init%28asset%29.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/model3d/init(asset:content:))*