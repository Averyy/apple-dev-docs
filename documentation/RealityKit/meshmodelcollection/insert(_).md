# insert(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Add a new model to the container. Returns true if added. Returns false if it already exists.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 26.0+
- visionOS

## Declaration

```swift
@discardableResult
mutating func insert(_ model: MeshResource.Model) -> Bool
```

## See Also

### Using the collection
- [func remove(id: String) -> MeshResource.Model?](./remove%28id%29.md)
  Remove a model by id.
- [func removeAll()](./removeall%28%29.md)
  Remove all the models.
- [func update(MeshResource.Model) -> MeshResource.Model?](./update%28_%29.md)
  Update an existing model. The old model is returned.
- [subscript(String) -> MeshResource.Model?](./subscript%28_%29.md)
  Read a model given its id.
- [var count: Int](./count.md)
  Number of models.
- [var isEmpty: Bool](./isempty.md)
  True if there are no models.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/meshmodelcollection/insert(_:))*