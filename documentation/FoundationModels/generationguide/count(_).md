# count(_:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Type Method

Enforces that the array has exactly a certain number of elements.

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
static func count<Element>(_ count: Int) -> GenerationGuide<[Element]> where Value == [Element]
```

**Other overloads**:

```swift
static func count<Element>(_ range: ClosedRange<Int>) -> GenerationGuide<[Element]> where Value == [Element]
```

## Discussion

A `count` generation guide may be used when you want to ensure the model produces exactly a certain number array elements, such as the number of items in a game’s shop.

```swift
@Generable
struct Shop {
    @Guide(description: "A creative name for a shop in a fantasy RPG")
    var name: String

    @Guide(description: "A list of items for sale", .count(3))
    var inventory: [ShopItem]
}
```

## See Also

### Constraining array generation
- [static func element<Element>(GenerationGuide<Element>) -> GenerationGuide<[Element]>](./element%28_%29.md)
  Enforces a guide on the elements within the array.
- [static func minimumCount<Element>(Int) -> GenerationGuide<[Element]>](./minimumcount%28_%29.md)
  Enforces a minimum number of elements in the array.
- [static func maximumCount<Element>(Int) -> GenerationGuide<[Element]>](./maximumcount%28_%29.md)
  Enforces a maximum number of elements in the array.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/generationguide/count(_:))*