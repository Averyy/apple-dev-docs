# ^(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator  
**Required**: Yes

Returns the result of performing a bitwise XOR operation on the two given values.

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
static func ^ (lhs: Self, rhs: Self) -> Self
```

## Discussion

A bitwise XOR operation, also known as an exclusive OR operation, results in a value that has each bit set to `1` where *one or the other but not both* of its arguments had that bit set to `1`. For example:

```swift
let x: UInt8 = 5          // 0b00000101
let y: UInt8 = 14         // 0b00001110
let z = x ^ y             // 0b00001011
// z == 11
```

## Parameters

- `lhs`: An integer value.
- `rhs`: Another integer value.

## Default Implementations

### BinaryInteger Implementations
- [static func ^ (Self, Self) -> Self](./op%28_,_%29-1nppt.md)
  Returns the result of performing a bitwise XOR operation on the two given values.

## See Also

### Bitwise Operations
- [static func & (Self, Self) -> Self](./amp%28_,_%29.md)
  Returns the result of performing a bitwise AND operation on the two given values.
- [static func &= (inout Self, Self)](./ampeq%28_,_%29.md)
  Stores the result of performing a bitwise AND operation on the two given values in the left-hand-side variable.
- [static func | (Self, Self) -> Self](./op%28_,_%29-6qhsw.md)
  Returns the result of performing a bitwise OR operation on the two given values.
- [static func |= (inout Self, Self)](./opeq%28_,_%29-4vfmj.md)
  Stores the result of performing a bitwise OR operation on the two given values in the left-hand-side variable.
- [static func ^= (inout Self, Self)](./opeq%28_,_%29-1fatv.md)
  Stores the result of performing a bitwise XOR operation on the two given values in the left-hand-side variable.
- [static func ~ (Self) -> Self](./tilde%28_%29.md)
  Returns the inverse of the bits set in the argument.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/binaryinteger/_(_:_:)-3qw5d)*