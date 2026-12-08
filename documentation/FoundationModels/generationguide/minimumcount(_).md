# minimumCount(_:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Type Method

Enforces a minimum number of elements in the array.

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
static func minimumCount<Element>(_ count: Int) -> GenerationGuide<[Element]> where Value == [Element]
```

## Discussion

The bounds are inclusive.

A `minimumCount` generation guide may be used when you want to ensure the model produces a number of array elements greater than or equal to some minimum value, such as the number of items in a game’s shop.

```swift
@Generable
struct Shop {
    @Guide(description: "A creative name for a shop in a fantasy RPG")
    var name: String

    @Guide(description: "A list of items for sale", .minimumCount(3))
    var inventory: [ShopItem]
}
```

## See Also

### Constraining array generation
- [static func element<Element>(GenerationGuide<Element>) -> GenerationGuide<[Element]>](./element%28_%29.md)
  Enforces a guide on the elements within the array.
- [static count(_:)](./count%28_%29.md)
  Enforces that the array has exactly a certain number of elements.
- [static func maximumCount<Element>(Int) -> GenerationGuide<[Element]>](./maximumcount%28_%29.md)
  Enforces a maximum number of elements in the array.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/generationguide/minimumcount(_:))*