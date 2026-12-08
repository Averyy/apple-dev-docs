# GenerationGuide

**Framework**: Foundation Models  
**Kind**: struct  
**Role**: Structure

Guides that control how values are generated.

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
struct GenerationGuide<Value>
```

## Mentions

- [Categorizing and organizing data with content tags](./categorizing-and-organizing-data-with-content-tags.md)

## Topics

### Creating a guide
- [macro Guide(description: String)](./guide%28description%29.md)
- [macro Guide(description:_:)](./guide%28description,_%29.md)
- [macro Guide(key: String, description: String?)](./guide%28key,description%29.md)
- [macro Guide(key:description:_:)](./guide%28key,description,_%29.md)
### Constraining array generation
- [static func element<Element>(GenerationGuide<Element>) -> GenerationGuide<[Element]>](./generationguide/element%28_%29.md)
  Enforces a guide on the elements within the array.
- [static count(_:)](./generationguide/count%28_%29.md)
  Enforces that the array has exactly a certain number of elements.
- [static func minimumCount<Element>(Int) -> GenerationGuide<[Element]>](./generationguide/minimumcount%28_%29.md)
  Enforces a minimum number of elements in the array.
- [static func maximumCount<Element>(Int) -> GenerationGuide<[Element]>](./generationguide/maximumcount%28_%29.md)
  Enforces a maximum number of elements in the array.
### Constraining number generation
- [static range(_:)](./generationguide/range%28_%29.md)
  Enforces values that fall within a range.
- [static minimum(_:)](./generationguide/minimum%28_%29.md)
  Enforces a minimum value.
- [static maximum(_:)](./generationguide/maximum%28_%29.md)
  Enforces a maximum value.
### Constraining string generation
- [static func constant(String) -> GenerationGuide<String>](./generationguide/constant%28_%29.md)
  Enforces that the string be precisely the given value.
- [static func anyOf([String]) -> GenerationGuide<String>](./generationguide/anyof%28_%29.md)
  Enforces that the string be one of the provided values.
- [static func pattern<Output>(Regex<Output>) -> GenerationGuide<String>](./generationguide/pattern%28_%29.md)
  Enforces that the string follows the pattern.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/generationguide)*