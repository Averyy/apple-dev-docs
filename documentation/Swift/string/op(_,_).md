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
static func < (lhs: String, rhs: String) -> Bool
```

## Discussion

This function is the only requirement of the `Comparable` protocol. The remainder of the relational operator functions are implemented by the standard library for any type that conforms to `Comparable`.

## Parameters

- `lhs`: A value to compare.
- `rhs`: Another value to compare.

## See Also

### Comparing Strings Using Operators
- [static func == (String, String) -> Bool](./eqeq%28_,_%29.md)
  Returns a Boolean value indicating whether two values are equal.
- [static func == <RHS>(Self, RHS) -> Bool](./eqeq%28_,_%29-8kzxf.md)
- [static func != (borrowing Self, borrowing Self) -> Bool](./noteq%28_,_%29-9vqnx.md)
  Returns a Boolean value indicating whether two values are not equal.
- [static func != <RHS>(Self, RHS) -> Bool](./noteq%28_,_%29-frzf.md)
- [static func < <RHS>(Self, RHS) -> Bool](./op%28_,_%29-8d1wy.md)
- [static func <= (borrowing Self, borrowing Self) -> Bool](./opeq%28_,_%29-5i1qy.md)
  Returns a Boolean value indicating whether the value of the first argument is less than or equal to that of the second argument.
- [static func <= <RHS>(Self, RHS) -> Bool](./opeq%28_,_%29-5y22v.md)
- [static func > (borrowing Self, borrowing Self) -> Bool](./op%28_,_%29-3izr3.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than that of the second argument.
- [static func > <RHS>(Self, RHS) -> Bool](./op%28_,_%29-6o7qv.md)
- [static func >= (borrowing Self, borrowing Self) -> Bool](./opeq%28_,_%29-5nvya.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than or equal to that of the second argument.
- [static func >= <RHS>(Self, RHS) -> Bool](./opeq%28_,_%29-nd86.md)
- [static func ~= (String, Substring) -> Bool](./tildeeq%28_,_%29.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/string/_(_:_:))*