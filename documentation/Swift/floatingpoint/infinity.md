# infinity

**Framework**: Swift  
**Kind**: property  
**Role**: Type Property  
**Required**: Yes

Positive infinity.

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
static var infinity: Self { get }
```

## Discussion

Infinity compares greater than all finite numbers and equal to other infinite values.

```swift
let x = Double.greatestFiniteMagnitude
let y = x * 2
// y == Double.infinity
// y > x
```

## See Also

### Accessing numeric constants
- [static var nan: Self](./nan.md)
  A quiet NaN (“not a number”).
- [static var pi: Self](./pi.md)
  The mathematical constant pi (π), approximately equal to 3.14159.
- [static var radix: Int](./radix.md)
  The radix, or base of exponentiation, for a floating-point type.
- [static var signalingNaN: Self](./signalingnan.md)
  A signaling NaN (“not a number”).
- [static var ulpOfOne: Self](./ulpofone.md)
  The unit in the last place of 1.0.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/infinity)*