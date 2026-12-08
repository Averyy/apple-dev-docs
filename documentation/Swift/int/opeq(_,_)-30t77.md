# %=(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator

Divides the first value by the second and stores the remainder in the left-hand-side variable.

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
static func %= (lhs: inout Int, rhs: Int)
```

## Discussion

The result has the same sign as `lhs` and has a magnitude less than `rhs.magnitude`.

```swift
var x = 22
x %= 5
// x == 2

var y = 22
y %= -5
// y == 2

var z = -22
z %= -5
// z == -2
```

## Parameters

- `lhs`: The value to divide.
- `rhs`: The value to divide `lhs` by. `rhs` must not be zero.

## See Also

### Arithmetic with Assignment
- [static func += (inout Int, Int)](./pluseq%28_,_%29.md)
  Adds two values and stores the result in the left-hand-side variable.
- [static func *= (inout Int, Int)](./stareq%28_,_%29.md)
  Multiplies two values and stores the result in the left-hand-side variable.
- [static func /= (inout Int, Int)](./opeq%28_,_%29-9lzpe.md)
  Divides the first value by the second and stores the quotient in the left-hand-side variable.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/int/_=(_:_:)-30t77)*