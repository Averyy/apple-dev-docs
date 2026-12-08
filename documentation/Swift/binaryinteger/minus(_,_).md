# -(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator  
**Required**: Yes

Subtracts one value from another and produces their difference.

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
override static func - (lhs: Self, rhs: Self) -> Self
```

## Discussion

The subtraction operator (`-`) calculates the difference of its two arguments. For example:

```swift
8 - 3                   // 5
-10 - 5                 // -15
100 - -5                // 105
10.5 - 100.0            // -89.5
```

You cannot use `-` with arguments of different types. To subtract values of different types, convert one of the values to the other value’s type.

```swift
let x: UInt8 = 21
let y: UInt = 1000000
y - UInt(x)             // 999979
```

The difference of the two arguments must be representable in the arguments’ type. In the following example, the result of `21 - 50` is less than zero, the minimum representable `UInt8` value:

```swift
x - 50                  // Overflow error
```

> **Note**: Overflow checking is not performed in `-Ounchecked` builds.

If you want to opt out of overflow checking and wrap the result in case of any overflow, use the overflow subtraction operator (`&-`).

```swift
x &- 50                 // 227
```

## Parameters

- `lhs`: A numeric value.
- `rhs`: The value to subtract from `lhs`.

## See Also

### Arithmetic
- [static func + (Self, Self) -> Self](./plus%28_,_%29.md)
  Adds two values and produces their sum.
- [static func * (Self, Self) -> Self](./star%28_,_%29.md)
  Multiplies two values and produces their product.
- [static func / (Self, Self) -> Self](./op%28_,_%29-8zc6l.md)
  Returns the quotient of dividing the first value by the second.
- [static func % (Self, Self) -> Self](./op%28_,_%29-30ngi.md)
  Returns the remainder of dividing the first value by the second.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/binaryinteger/-(_:_:))*