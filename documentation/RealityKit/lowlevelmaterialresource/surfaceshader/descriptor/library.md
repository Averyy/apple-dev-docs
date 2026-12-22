# library

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The Metal library that contains the function.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var library: any MTLLibrary { get set }
```

## See Also

### Configuring the shader function
- [var name: String](./name.md)
  The name of the Metal function in the library.
- [var constantValues: MTLFunctionConstantValues](./constantvalues.md)
  The constant values to use when creating the function. These correspond to constants defined in your Metal code.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmaterialresource/surfaceshader/descriptor/library)*