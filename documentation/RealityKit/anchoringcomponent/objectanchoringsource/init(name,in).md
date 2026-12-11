# init(name:in:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates the object anchoring source by reference object file asset with provided name and bundle.

**Availability**:
- visionOS 2.0+

## Declaration

```swift
init(name: String, in bundle: Bundle = .main)
```

## Parameters

- `name`: The name of the reference object in the bundle.
- `bundle`: The bundle to load from.

## See Also

### Creating an object anchoring source
- [init(referenceObject: Data)](./init%28referenceobject%29.md)
  Creates the object anchoring source by reference object file data.
- [init(URL)](./init%28_%29.md)
  Creates the object anchoring source by reference object file URL.
- [init(group: String, name: String)](./init%28group,name%29.md)
  Creates the object anchoring source by group and name in AR Resources.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/anchoringcomponent/objectanchoringsource/init(name:in:))*