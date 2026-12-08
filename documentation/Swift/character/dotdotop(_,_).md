# ..<(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator

Returns a half-open range that contains its lower bound but not its upper bound.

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
static func ..< (minimum: Self, maximum: Self) -> Range<Self>
```

## Discussion

Use the half-open range operator (`..<`) to create a range of any type that conforms to the `Comparable` protocol. This example creates a `Range<Double>` from zero up to, but not including, 5.0.

```swift
let lessThanFive = 0.0..<5.0
print(lessThanFive.contains(3.14))  // Prints "true"
print(lessThanFive.contains(5.0))   // Prints "false"
```

> **Precondition**: `minimum <= maximum`.

## Parameters

- `minimum`: The lower bound for the range.
- `maximum`: The upper bound for the range.

## See Also

### Creating a Range Expression
- [static func ... (Self, Self) -> ClosedRange<Self>](./dotdotdot%28_,_%29.md)
  Returns a closed range that contains both of its bounds.
- [static func ... (Self, Self) -> ClosedRange<Self>](./dotdotdot%28_,_%29.md)
  Returns a closed range that contains both of its bounds.
- [static func ..< (Self) -> PartialRangeUpTo<Self>](./dotdotop%28_%29.md)
  Returns a partial range up to, but not including, its upper bound.
- [static func ... (Self) -> PartialRangeThrough<Self>](./dotdotdot%28_%29-4mm4x.md)
  Returns a partial range up to, and including, its upper bound.
- [static func ... (Self) -> PartialRangeFrom<Self>](./dotdotdot%28_%29-6ct59.md)
  Returns a partial range extending upward from a lower bound.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/character/'.._(_:_:))*