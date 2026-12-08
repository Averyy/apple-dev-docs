# maximum(_:_:)

**Framework**: Swift  
**Kind**: method  
**Role**: Type Method  
**Required**: Yes

Returns the greater of the two given values.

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
static func maximum(_ x: Self, _ y: Self) -> Self
```

## Return Value

The greater of `x` and `y`, or whichever is a number if the other is NaN.

## Discussion

This method returns the maximum of two values, preserving order and eliminating NaN when possible. For two values `x` and `y`, the result of `maximum(x, y)` is `x` if `x > y`, `y` if `x <= y`, or whichever of `x` or `y` is a number if the other is a quiet NaN. If both `x` and `y` are NaN, or either `x` or `y` is a signaling NaN, the result is NaN.

```swift
Double.maximum(10.0, -25.0)
// 10.0
Double.maximum(10.0, .nan)
// 10.0
Double.maximum(.nan, -25.0)
// -25.0
Double.maximum(.nan, .nan)
// nan
```

The `maximum` method implements the `maxNum` operation defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933).

## Parameters

- `x`: A floating-point value.
- `y`: Another floating-point value.

## Default Implementations

### FloatingPoint Implementations
- [static func maximum(Self, Self) -> Self](./maximum%28_,_%29-1dfa.md)
  Returns the greater of the two given values.

## See Also

### Comparing values
- [func isEqual(to: Self) -> Bool](./isequal%28to%29.md)
  Returns a Boolean value indicating whether this instance is equal to the given value.
- [func isLess(than: Self) -> Bool](./isless%28than%29.md)
  Returns a Boolean value indicating whether this instance is less than the given value.
- [func isLessThanOrEqualTo(Self) -> Bool](./islessthanorequalto%28_%29.md)
  Returns a Boolean value indicating whether this instance is less than or equal to the given value.
- [func isTotallyOrdered(belowOrEqualTo: Self) -> Bool](./istotallyordered%28beloworequalto%29.md)
  Returns a Boolean value indicating whether this instance should precede or tie positions with the given value in an ascending sort.
- [static func maximumMagnitude(Self, Self) -> Self](./maximummagnitude%28_,_%29.md)
  Returns the value with greater magnitude.
- [static func minimum(Self, Self) -> Self](./minimum%28_,_%29.md)
  Returns the lesser of the two given values.
- [static func minimumMagnitude(Self, Self) -> Self](./minimummagnitude%28_,_%29.md)
  Returns the value with lesser magnitude.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/maximum(_:_:))*