# minimum(_:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Type Method

Enforces a minimum value.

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
static func minimum(_ value: Decimal) -> GenerationGuide<Decimal>
```

Available when `Value` is `Decimal`.

**Other overloads**:

```swift
static func minimum(_ value: Double) -> GenerationGuide<Double>
```

```swift
static func minimum(_ value: Float) -> GenerationGuide<Float>
```

```swift
static func minimum(_ value: Int) -> GenerationGuide<Int>
```

## Discussion

Use a `minimum` generation guide — whose bounds are inclusive — to ensure the model produces a value greater than or equal to some minimum value. For example, you can specify that all characters in your game start at level 0.75:

```swift
@Generable
struct GameCharacter {
    @Guide(description: "A creative name appropriate for a fantasy RPG character")
    var name: String

    @Guide(description: "A level for the character", .minimum(0.75))
    var level: Decimal
}
```

## See Also

### Constraining number generation
- [static range(_:)](./range%28_%29.md)
  Enforces values that fall within a range.
- [static maximum(_:)](./maximum%28_%29.md)
  Enforces a maximum value.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/generationguide/minimum(_:))*