# all

**Framework**: RealityKit  
**Kind**: property  
**Role**: Type Property

Apply to all models and instances.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
static var all: MeshScope { get }
```

## See Also

### Creating a mesh scope
- [static func model(name: String, part: String?) -> MeshScope](./model%28name,part%29.md)
  Apply to model by `name`, all parts if `part` is nil, otherwise only to the specific `part`.
- [static func instance(name: String, part: String?) -> MeshScope](./instance%28name,part%29.md)
  Apply to instance by `name`, all parts if `part` is nil, otherwise only to the specific `part`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/meshscope/all)*