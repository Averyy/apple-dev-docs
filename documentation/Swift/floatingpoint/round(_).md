# round(_:)

**Framework**: Swift  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Rounds the value to an integral value using the specified rounding rule.

**Availability**:
- iOS 8.0+
- iPadOS 8.0+
- Mac Catalyst 13.0+
- macOS 10.10+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
mutating func round(_ rule: FloatingPointRoundingRule)
```

## Discussion

The following example rounds a value using four different rounding rules:

```swift
// Equivalent to the C 'round' function:
var w = 6.5
w.round(.toNearestOrAwayFromZero)
// w == 7.0

// Equivalent to the C 'trunc' function:
var x = 6.5
x.round(.towardZero)
// x == 6.0

// Equivalent to the C 'ceil' function:
var y = 6.5
y.round(.up)
// y == 7.0

// Equivalent to the C 'floor' function:
var z = 6.5
z.round(.down)
// z == 6.0
```

For more information about the available rounding rules, see the `FloatingPointRoundingRule` enumeration. To round a value using the default “schoolbook rounding” of `.toNearestOrAwayFromZero`, you can use the shorter `round()` method instead.

```swift
var w1 = 6.5
w1.round()
// w1 == 7.0
```

## Parameters

- `rule`: The rounding rule to use.

## See Also

### Rounding
- [func round()](./round%28%29.md)
- [func rounded() -> Self](./rounded%28%29.md)
- [func rounded(FloatingPointRoundingRule) -> Self](./rounded%28_%29.md)
  Returns this value rounded to an integral value using the specified rounding rule.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/round(_:))*