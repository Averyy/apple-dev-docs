# pattern(_:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Type Method

Enforces that the string follows the pattern.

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
static func pattern<Output>(_ regex: Regex<Output>) -> GenerationGuide<String>
```

Available when `Value` is `String`.

## See Also

### Constraining string generation
- [static func constant(String) -> GenerationGuide<String>](./constant%28_%29.md)
  Enforces that the string be precisely the given value.
- [static func anyOf([String]) -> GenerationGuide<String>](./anyof%28_%29.md)
  Enforces that the string be one of the provided values.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/generationguide/pattern(_:))*