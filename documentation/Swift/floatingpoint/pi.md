# pi

**Framework**: Swift  
**Kind**: property  
**Role**: Type Property  
**Required**: Yes

The mathematical constant pi (π), approximately equal to 3.14159.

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
static var pi: Self { get }
```

## Discussion

When measuring an angle in radians, π is equivalent to a half-turn.

This value is rounded toward zero to keep user computations with angles from inadvertently ending up in the wrong quadrant. A type that conforms to the `FloatingPoint` protocol provides the value for `pi` at its best possible precision.

```swift
print(Double.pi)
// Prints "3.14159265358979"
```

## See Also

### Accessing numeric constants
- [static var infinity: Self](./infinity.md)
  Positive infinity.
- [static var nan: Self](./nan.md)
  A quiet NaN (“not a number”).
- [static var radix: Int](./radix.md)
  The radix, or base of exponentiation, for a floating-point type.
- [static var signalingNaN: Self](./signalingnan.md)
  A signaling NaN (“not a number”).
- [static var ulpOfOne: Self](./ulpofone.md)
  The unit in the last place of 1.0.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/pi)*