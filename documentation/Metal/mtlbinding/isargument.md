# isArgument

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

A Boolean value that indicates whether the binding is a parameter of the function.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
var isArgument: Bool { get }
```

```objc
@property (readonly, getter=isArgument) BOOL argument;
```

## See Also

### Inspecting access and usage
- [var access: MTLBindingAccess](./access.md)
  The read and write access that the function has to the resource.
- [var isUsed: Bool](./isused.md)
  A Boolean value that indicates whether the function code uses the binding.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlbinding/isargument)*