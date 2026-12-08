# addingProduct(_:_:)

**Framework**: Swift  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Returns the result of adding the product of the two given values to this value, computed without intermediate rounding.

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
func addingProduct(_ lhs: Self, _ rhs: Self) -> Self
```

## Return Value

The product of `lhs` and `rhs`, added to this value.

## Discussion

This method is equivalent to the C `fma` function and implements the `fusedMultiplyAdd` operation defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933).

## Parameters

- `lhs`: One of the values to multiply before adding to this value.
- `rhs`: The other value to multiply.

## Default Implementations

### FloatingPoint Implementations
- [func addingProduct(Self, Self) -> Self](./addingproduct%28_,_%29-81yl5.md)
  Returns the result of adding the product of the two given values to this value, computed without intermediate rounding.

## See Also

### Performing calculations
- [func addProduct(Self, Self)](./addproduct%28_,_%29.md)
  Adds the product of the two given values to this value in place, computed without intermediate rounding.
- [func remainder(dividingBy: Self) -> Self](./remainder%28dividingby%29.md)
  Returns the remainder of this value divided by the given value.
- [func formRemainder(dividingBy: Self)](./formremainder%28dividingby%29.md)
  Replaces this value with the remainder of itself divided by the given value.
- [func squareRoot() -> Self](./squareroot%28%29.md)
  Returns the square root of the value, rounded to a representable value.
- [func formSquareRoot()](./formsquareroot%28%29.md)
  Replaces this value with its square root, rounded to a representable value.
- [func truncatingRemainder(dividingBy: Self) -> Self](./truncatingremainder%28dividingby%29.md)
  Returns the remainder of this value divided by the given value using truncating division.
- [func formTruncatingRemainder(dividingBy: Self)](./formtruncatingremainder%28dividingby%29.md)
  Replaces this value with the remainder of itself divided by the given value using truncating division.
- [func negate()](./negate%28%29.md)
  Replaces this value with its additive inverse.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/addingproduct(_:_:))*