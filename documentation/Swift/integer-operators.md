# Integer Operators

**Framework**: Swift  
**Role**: API Collection

Perform arithmetic and bitwise operations or compare values.

## Topics

### Arithmetic
- [static func + (Int, Int) -> Int](./int/plus%28_,_%29.md)
  Adds two values and produces their sum.
- [static func - (Int, Int) -> Int](./int/minus%28_,_%29.md)
  Subtracts one value from another and produces their difference.
- [static func * (Int, Int) -> Int](./int/star%28_,_%29.md)
  Multiplies two values and produces their product.
- [static func / (Int, Int) -> Int](./int/op%28_,_%29-7j9bj.md)
  Returns the quotient of dividing the first value by the second.
- [static func % (Int, Int) -> Int](./int/op%28_,_%29-6lyj3.md)
  Returns the remainder of dividing the first value by the second.
### Arithmetic with Assignment
- [static func += (inout Int, Int)](./int/pluseq%28_,_%29.md)
  Adds two values and stores the result in the left-hand-side variable.
- [static func *= (inout Int, Int)](./int/stareq%28_,_%29.md)
  Multiplies two values and stores the result in the left-hand-side variable.
- [static func /= (inout Int, Int)](./int/opeq%28_,_%29-9lzpe.md)
  Divides the first value by the second and stores the quotient in the left-hand-side variable.
- [static func %= (inout Int, Int)](./int/opeq%28_,_%29-30t77.md)
  Divides the first value by the second and stores the remainder in the left-hand-side variable.
### Masked Arithmetic
- [static func &+ (Self, Self) -> Self](./int/ampplus%28_,_%29.md)
  Returns the sum of the two given values, wrapping the result in case of any overflow.
- [static func &- (Self, Self) -> Self](./int/ampminus%28_,_%29.md)
  Returns the difference of the two given values, wrapping the result in case of any overflow.
- [static func &* (Self, Self) -> Self](./int/ampstar%28_,_%29.md)
  Returns the product of the two given values, wrapping the result in case of any overflow.
- [static func &+= (inout Self, Self)](./int/amppluseq%28_,_%29.md)
  Adds two values and stores the result in the left-hand-side variable, wrapping any overflow.
- [static func &-= (inout Self, Self)](./int/ampminuseq%28_,_%29.md)
  Subtracts the second value from the first and stores the difference in the left-hand-side variable, wrapping any overflow.
- [static func &*= (inout Self, Self)](./int/ampstareq%28_,_%29.md)
  Multiplies two values and stores the result in the left-hand-side variable, wrapping any overflow.
### Bitwise Operations
- [static func & (Int, Int) -> Int](./int/amp%28_,_%29.md)
  Returns the result of performing a bitwise AND operation on the two given values.
- [static func &= (inout Int, Int)](./int/ampeq%28_,_%29.md)
  Stores the result of performing a bitwise AND operation on the two given values in the left-hand-side variable.
- [static func | (Int, Int) -> Int](./int/op%28_,_%29-26x3w.md)
  Returns the result of performing a bitwise OR operation on the two given values.
- [static func |= (inout Int, Int)](./int/opeq%28_,_%29-4b29i.md)
  Stores the result of performing a bitwise OR operation on the two given values in the left-hand-side variable.
- [static func ^ (Int, Int) -> Int](./int/op%28_,_%29-591r5.md)
  Returns the result of performing a bitwise XOR operation on the two given values.
- [static func ^= (inout Int, Int)](./int/opeq%28_,_%29-1ypi9.md)
  Stores the result of performing a bitwise XOR operation on the two given values in the left-hand-side variable.
- [static func ~ (Self) -> Self](./int/tilde%28_%29.md)
  Returns the inverse of the bits set in the argument.
### Bit Shift
- [static func << <Other>(Self, Other) -> Self](./int/opop%28_,_%29-60q97.md)
  Returns the result of shifting a value’s binary representation the specified number of digits to the left.
- [static func << <RHS>(Self, RHS) -> Self](./int/opop%28_,_%29-2xfjq.md)
  Returns the result of shifting a value’s binary representation the specified number of digits to the left.
- [static func <<= <Other>(inout Self, Other)](./int/opopeq%28_,_%29-66xgb.md)
  Stores the result of shifting a value’s binary representation the specified number of digits to the left in the left-hand-side variable.
- [static func >> <Other>(Self, Other) -> Self](./int/opop%28_,_%29-635pg.md)
  Returns the result of shifting a value’s binary representation the specified number of digits to the right.
- [static func >> <RHS>(Self, RHS) -> Self](./int/opop%28_,_%29-97tkh.md)
  Returns the result of shifting a value’s binary representation the specified number of digits to the right.
- [static func >>= <Other>(inout Self, Other)](./int/opopeq%28_,_%29-9p0ct.md)
  Stores the result of shifting a value’s binary representation the specified number of digits to the right in the left-hand-side variable.
- [static func &<< (Int, Int) -> Int](./int/ampopop%28_,_%29-3euzz.md)
  Returns the result of shifting a value’s binary representation the specified number of digits to the left, masking the shift amount to the type’s bit width.
- [static func &<< <Other>(Self, Other) -> Self](./int/ampopop%28_,_%29-voti.md)
  Returns the result of shifting a value’s binary representation the specified number of digits to the left, masking the shift amount to the type’s bit width.
- [static func &<<= (inout Int, Int)](./int/ampopopeq%28_,_%29-58orm.md)
  Returns the result of shifting a value’s binary representation the specified number of digits to the left, masking the shift amount to the type’s bit width, and stores the result in the left-hand-side variable.
- [static func &<<= <Other>(inout Self, Other)](./int/ampopopeq%28_,_%29-13miv.md)
  Returns the result of shifting a value’s binary representation the specified number of digits to the left, masking the shift amount to the type’s bit width, and stores the result in the left-hand-side variable.
- [static func &>> (Int, Int) -> Int](./int/ampopop%28_,_%29-35o0c.md)
  Returns the result of shifting a value’s binary representation the specified number of digits to the right, masking the shift amount to the type’s bit width.
- [static func &>> <Other>(Self, Other) -> Self](./int/ampopop%28_,_%29-76ndv.md)
  Returns the result of shifting a value’s binary representation the specified number of digits to the right, masking the shift amount to the type’s bit width.
- [static func &>>= (inout Int, Int)](./int/ampopopeq%28_,_%29-2i06i.md)
  Calculates the result of shifting a value’s binary representation the specified number of digits to the right, masking the shift amount to the type’s bit width, and stores the result in the left-hand-side variable.
- [static func &>>= <Other>(inout Self, Other)](./int/ampopopeq%28_,_%29-704vj.md)
  Calculates the result of shifting a value’s binary representation the specified number of digits to the right, masking the shift amount to the type’s bit width, and stores the result in the left-hand-side variable.
### Negation
- [static func - (Self) -> Self](./int/minus%28_%29.md)
  Returns the additive inverse of the specified value.
- [static func + (Self) -> Self](./int/plus%28_%29.md)
  Returns the given number unchanged.
### Comparison
- [static func == (Int, Int) -> Bool](./int/eqeq%28_,_%29.md)
  Returns a Boolean value indicating whether two values are equal.
- [static func == <Other>(Self, Other) -> Bool](./int/eqeq%28_,_%29-1zalu.md)
  Returns a Boolean value indicating whether the two given values are equal.
- [static func != (Int, Int) -> Bool](./int/noteq%28_,_%29.md)
- [static func != <Other>(Self, Other) -> Bool](./int/noteq%28_,_%29-4jphg.md)
  Returns a Boolean value indicating whether the two given values are not equal.
- [static func < (Int, Int) -> Bool](./int/op%28_,_%29-3wpum.md)
  Returns a Boolean value indicating whether the value of the first argument is less than that of the second argument.
- [static func < <Other>(Self, Other) -> Bool](./int/op%28_,_%29-3r70c.md)
  Returns a Boolean value indicating whether the value of the first argument is less than that of the second argument.
- [static func <= (Int, Int) -> Bool](./int/opeq%28_,_%29-28qlv.md)
  Returns a Boolean value indicating whether the value of the first argument is less than or equal to that of the second argument.
- [static func <= <Other>(Self, Other) -> Bool](./int/opeq%28_,_%29-yera.md)
  Returns a Boolean value indicating whether the value of the first argument is less than or equal to that of the second argument.
- [static func > (Int, Int) -> Bool](./int/op%28_,_%29-9cdiy.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than that of the second argument.
- [static func > <Other>(Self, Other) -> Bool](./int/op%28_,_%29-7d57p.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than that of the second argument.
- [static func >= (Int, Int) -> Bool](./int/opeq%28_,_%29-443dp.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than or equal to that of the second argument.
- [static func >= <Other>(Self, Other) -> Bool](./int/opeq%28_,_%29-7v58y.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than or equal to that of the second argument.
### Range Expressions
- [static func ..< (Self, Self) -> Range<Self>](./int/dotdotop%28_,_%29.md)
  Returns a half-open range that contains its lower bound but not its upper bound.
- [static func ... (Self, Self) -> ClosedRange<Self>](./int/dotdotdot%28_,_%29.md)
  Returns a closed range that contains both of its bounds.
- [static func ... (Self) -> PartialRangeFrom<Self>](./int/dotdotdot%28_%29-6ct66.md)
  Returns a partial range extending upward from a lower bound.
- [static func ..< (Self) -> PartialRangeUpTo<Self>](./int/dotdotop%28_%29.md)
  Returns a partial range up to, but not including, its upper bound.
- [static func ... (Self) -> PartialRangeThrough<Self>](./int/dotdotdot%28_%29-4mm5u.md)
  Returns a partial range up to, and including, its upper bound.
### Deprecated
- [static func -= (inout Int, Int)](./int/minuseq%28_,_%29.md)
  Subtracts the second value from the first and stores the difference in the left-hand-side variable.

## See Also

### Performing Calculations
- [func negate()](./int/negate%28%29.md)
  Replaces this value with its additive inverse.
- [func quotientAndRemainder(dividingBy: Self) -> (quotient: Self, remainder: Self)](./int/quotientandremainder%28dividingby%29.md)
  Returns the quotient and remainder of this value divided by the given value.
- [func isMultiple(of: Self) -> Bool](./int/ismultiple%28of%29.md)
  Returns `true` if this value is a multiple of the given value, and `false` otherwise.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/integer-operators)*