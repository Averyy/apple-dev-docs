# init(named:in:constantValues:uniformsSize:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a descriptor for a geometry modifier that accepts a custom uniforms argument buffer.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(named name: String, in library: any MTLLibrary, constantValues: MTLFunctionConstantValues = .init(), uniformsSize: Int)
```

## Discussion

Use this initializer when your Metal geometry modifier function reads per-draw parameters through a custom uniforms argument buffer, using the same mechanism as [`withMutableUniforms(ofType:stage:_:)`](../../../custommaterial/withmutableuniforms%28oftype,stage,_%29.md). The function must be `[[stitchable]]` and declare the uniforms as a second `constant T &customParams` parameter:

```cpp
[[stitchable]]
void myGeometryModifier(realitykit::geometry_parameters params,
                        constant MyUniforms &customParams) { ... }
```

The renderer sizes the uniforms buffer to `uniformsSize` bytes and configures the argument table automatically.

## Parameters

- `name`: The name of the Metal function in the library.
- `library`: The Metal library that contains the function.
- `constantValues`: The Metal function constant values to specialize the function with. The function descriptor takes a snapshot of the constant values passed in.
- `uniformsSize`: The size of the custom uniforms buffer, in bytes.

## See Also

### Creating a descriptor
- [init(named: String, in: any MTLLibrary, constantValues: MTLFunctionConstantValues)](./init%28named,in,constantvalues%29.md)
  Creates a descriptor referencing the named function in the given library, with the provided function constant values.
- [init(named: String, in: any MTLLibrary)](./init%28named,in%29.md)
  Creates a descriptor referencing the named function in the given library.
- [init<UniformsType>(named: String, in: any MTLLibrary, constantValues: MTLFunctionConstantValues, uniformsType: UniformsType.Type)](./init%28named,in,constantvalues,uniformstype%29.md)
  Creates a descriptor for a geometry modifier that accepts a custom uniforms argument buffer, deriving the buffer size from `uniformsType`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelmaterialresource/geometrymodifier/descriptor/init(named:in:constantvalues:uniformssize:))*