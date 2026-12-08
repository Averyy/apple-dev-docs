# index

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The index that identifies where the resource binds.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
var index: Int { get }
```

```objc
@property (readonly) NSUInteger index;
```

## Discussion

When a shader attribute declares the resource, this value is the index in that attribute, such as `n` in `[[buffer(n)]]` or `[[texture(n)]]`. Each kind of attribute has a separate set of slots.

For a tensor in a machine learning pipeline, this value is the position of the tensor in the pipeline’s inputs and outputs, with the inputs first. For an imageblock or an object payload, this value has no meaning.

## See Also

### Identifying the binding
- [var name: String](./name.md)
  The name that identifies the resource.
- [var type: MTLBindingType](./type.md)
  The kind of resource that the binding describes.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlbinding/index)*