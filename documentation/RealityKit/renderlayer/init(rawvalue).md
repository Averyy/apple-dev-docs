# init(rawValue:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a custom render layer with the specified runtime name.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init?(rawValue: String)
```

## Return Value

A new render layer, or `nil` if `rawValue` is empty.

## Discussion

Use this failable initializer when the layer name comes from a runtime string, such as user input or data loaded from a file. To define a layer constant from a string literal, use [`init(_:)`](./init%28_%29.md) instead.

Use descriptive names with namespace prefixes such as `"com.myapp.hero"` or `"com.myapp.background"` to avoid conflicts with other layers.

## Parameters

- `rawValue`: A unique name for this layer.

## See Also

### Creating a render layer
- [init(StaticString)](./init%28_%29.md)
  Creates a custom render layer with the specified compile-time constant name.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/renderlayer/init(rawvalue:))*