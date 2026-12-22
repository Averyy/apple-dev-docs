# init(named:in:constantValues:uniformsType:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a descriptor for a geometry modifier that accepts a custom uniforms argument buffer, deriving the buffer size from `uniformsType`.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init<UniformsType>(named name: String, in library: any MTLLibrary, constantValues: MTLFunctionConstantValues = .init(), uniformsType: UniformsType.Type)
```

## Discussion

Equivalent to calling [`init(named:in:constantValues:uniformsSize:)`](./init%28named,in,constantvalues,uniformssize%29.md) with `MemoryLayout<UniformsType>.size`.

## Parameters

- `name`: The name of the Metal function in the library.
- `library`: The Metal library that contains the function.
- `constantValues`: The Metal function constant values to specialize the function with. The function descriptor takes a snapshot of the constant values passed in.
- `uniformsType`: The Swift type that mirrors your Metal uniforms struct.

## See Also

### Creating a descriptor
- [init(named: String, in: any MTLLibrary, constantValues: MTLFunctionConstantValues)](./init%28named,in,constantvalues%29.md)
  Creates a descriptor referencing the named function in the given library, with the provided function constant values.
- [init(named: String, in: any MTLLibrary)](./init%28named,in%29.md)
  Creates a descriptor referencing the named function in the given library.
- [init(named: String, in: any MTLLibrary, constantValues: MTLFunctionConstantValues, uniformsSize: Int)](./init%28named,in,constantvalues,uniformssize%29.md)
  Creates a descriptor for a geometry modifier that accepts a custom uniforms argument buffer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmaterialresource/geometrymodifier/descriptor/init(named:in:constantvalues:uniformstype:))*