# anyOf(_:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Type Method

Enforces that the string be one of the provided values.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 27.0+
- visionOS 26.0+
- watchOS 27.0+

## Declaration

```swift
static func anyOf(_ values: [String]) -> GenerationGuide<String>
```

Available when `Value` is `String`.

## See Also

### Constraining string generation
- [static func constant(String) -> GenerationGuide<String>](./constant%28_%29.md)
  Enforces that the string be precisely the given value.
- [static func pattern<Output>(Regex<Output>) -> GenerationGuide<String>](./pattern%28_%29.md)
  Enforces that the string follows the pattern.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/generationguide/anyof(_:))*