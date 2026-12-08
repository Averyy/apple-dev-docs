# name

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The name that identifies the resource.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
var name: String { get }
```

```objc
@property (readonly) NSString * name;
```

## Discussion

When a shader function declares the resource, this value is the name of the parameter or the global variable.

For a tensor in a machine learning pipeline, this value is the name of the model input or output.

## See Also

### Identifying the binding
- [var type: MTLBindingType](./type.md)
  The kind of resource that the binding describes.
- [var index: Int](./index.md)
  The index that identifies where the resource binds.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlbinding/name)*