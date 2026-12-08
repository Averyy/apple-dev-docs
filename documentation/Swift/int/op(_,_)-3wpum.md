# <(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator

Returns a Boolean value indicating whether the value of the first argument is less than that of the second argument.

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
static func < (lhs: Int, rhs: Int) -> Bool
```

## Discussion

This function is the only requirement of the `Comparable` protocol. The remainder of the relational operator functions are implemented by the standard library for any type that conforms to `Comparable`.

## Parameters

- `lhs`: A value to compare.
- `rhs`: Another value to compare.

## See Also

### Comparison
- [static func == (Int, Int) -> Bool](./eqeq%28_,_%29.md)
  Returns a Boolean value indicating whether two values are equal.
- [static func == <Other>(Self, Other) -> Bool](./eqeq%28_,_%29-1zalu.md)
  Returns a Boolean value indicating whether the two given values are equal.
- [static func != (Int, Int) -> Bool](./noteq%28_,_%29.md)
- [static func != <Other>(Self, Other) -> Bool](./noteq%28_,_%29-4jphg.md)
  Returns a Boolean value indicating whether the two given values are not equal.
- [static func < <Other>(Self, Other) -> Bool](./op%28_,_%29-3r70c.md)
  Returns a Boolean value indicating whether the value of the first argument is less than that of the second argument.
- [static func <= (Int, Int) -> Bool](./opeq%28_,_%29-28qlv.md)
  Returns a Boolean value indicating whether the value of the first argument is less than or equal to that of the second argument.
- [static func <= <Other>(Self, Other) -> Bool](./opeq%28_,_%29-yera.md)
  Returns a Boolean value indicating whether the value of the first argument is less than or equal to that of the second argument.
- [static func > (Int, Int) -> Bool](./op%28_,_%29-9cdiy.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than that of the second argument.
- [static func > <Other>(Self, Other) -> Bool](./op%28_,_%29-7d57p.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than that of the second argument.
- [static func >= (Int, Int) -> Bool](./opeq%28_,_%29-443dp.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than or equal to that of the second argument.
- [static func >= <Other>(Self, Other) -> Bool](./opeq%28_,_%29-7v58y.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than or equal to that of the second argument.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/int/_(_:_:)-3wpum)*