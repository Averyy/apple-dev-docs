# element(_:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Type Method

Enforces a guide on the elements within the array.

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
static func element<Element>(_ guide: GenerationGuide<Element>) -> GenerationGuide<[Element]> where Value == [Element]
```

## Discussion

An `element` generation guide may be used when you want to apply guides to the values a model produces within an array. For example, you may want to generate an array of integers, where all the integers are in the range 0-9.

```swift
@Generable
struct FortuneCookie {
    @Guide(description: "A fortune from a fortune cookie")
    var name: String

    @Guide(description: "A list lucky numbers", .element(.range(0...9)), .count(4))
    var luckyNumbers: [Int]
}
```

## See Also

### Constraining array generation
- [static count(_:)](./count%28_%29.md)
  Enforces that the array has exactly a certain number of elements.
- [static func minimumCount<Element>(Int) -> GenerationGuide<[Element]>](./minimumcount%28_%29.md)
  Enforces a minimum number of elements in the array.
- [static func maximumCount<Element>(Int) -> GenerationGuide<[Element]>](./maximumcount%28_%29.md)
  Enforces a maximum number of elements in the array.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/generationguide/element(_:))*