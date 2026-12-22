# init(named:in:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a descriptor referencing the named function in the given library.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(named name: String, in library: any MTLLibrary)
```

## Parameters

- `name`: The name of the Metal function in the library.
- `library`: The Metal library that contains the function.

## See Also

### Creating a descriptor
- [init(named: String, in: any MTLLibrary, constantValues: MTLFunctionConstantValues)](./init%28named,in,constantvalues%29.md)
  Creates a descriptor referencing the named function in the given library, with the provided function constant values.
- [init(named: String, in: any MTLLibrary, constantValues: MTLFunctionConstantValues, uniformsSize: Int)](./init%28named,in,constantvalues,uniformssize%29.md)
  Creates a descriptor for a geometry modifier that accepts a custom uniforms argument buffer.
- [init<UniformsType>(named: String, in: any MTLLibrary, constantValues: MTLFunctionConstantValues, uniformsType: UniformsType.Type)](./init%28named,in,constantvalues,uniformstype%29.md)
  Creates a descriptor for a geometry modifier that accepts a custom uniforms argument buffer, deriving the buffer size from `uniformsType`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmaterialresource/geometrymodifier/descriptor/init(named:in:))*