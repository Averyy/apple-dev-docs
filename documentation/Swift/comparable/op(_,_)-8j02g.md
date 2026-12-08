# >(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator  
**Required**: Yes

Returns a Boolean value indicating whether the value of the first argument is greater than that of the second argument.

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
static func > (lhs: borrowing Self, rhs: borrowing Self) -> Bool
```

## Parameters

- `lhs`: A value to compare.
- `rhs`: Another value to compare.

## Default Implementations

### Comparable Implementations
- [static func > <Other>(Self, Other) -> Bool](./op%28_,_%29-2lu7e.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than that of the second argument.
- [static func > (borrowing Self, borrowing Self) -> Bool](./op%28_,_%29-7sl8k.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than that of the second argument.
- [static func > (Self, Self) -> Bool](./op%28_,_%29-7sv3e.md)
- [static func > (Self, Self) -> Bool](./op%28_,_%29-7yy2z.md)
- [static func > <RHS>(Self, RHS) -> Bool](./op%28_,_%29-91z6r.md)

## See Also

### Comparable Requirements
- [static func < (borrowing Self, borrowing Self) -> Bool](./op%28_,_%29-9jp4d.md)
  Returns a Boolean value indicating whether the value of the first argument is less than that of the second argument.
- [static func <= (borrowing Self, borrowing Self) -> Bool](./opeq%28_,_%29-buc5.md)
  Returns a Boolean value indicating whether the value of the first argument is less than or equal to that of the second argument.
- [static func >= (borrowing Self, borrowing Self) -> Bool](./opeq%28_,_%29-4hu01.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than or equal to that of the second argument.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/comparable/_(_:_:)-8j02g)*