# access

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The read and write access that the function has to the resource.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
var access: MTLBindingAccess { get }
```

```objc
@property (readonly) MTLBindingAccess access;
```

## Discussion

The value shows whether the function reads the resource, writes it, or does both. For the list of values, see [`MTLBindingAccess`](../mtlbindingaccess.md).

## See Also

### Inspecting access and usage
- [var isUsed: Bool](./isused.md)
  A Boolean value that indicates whether the function code uses the binding.
- [var isArgument: Bool](./isargument.md)
  A Boolean value that indicates whether the binding is a parameter of the function.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlbinding/access)*