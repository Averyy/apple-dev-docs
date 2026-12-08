# type

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The kind of resource that the binding describes.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
var type: MTLBindingType { get }
```

```objc
@property (readonly) MTLBindingType type;
```

## Discussion

Check this value before you cast the binding to a more specific protocol, such as [`MTLBufferBinding`](../mtlbufferbinding.md).

## See Also

### Identifying the binding
- [var name: String](./name.md)
  The name that identifies the resource.
- [var index: Int](./index.md)
  The index that identifies where the resource binds.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlbinding/type)*