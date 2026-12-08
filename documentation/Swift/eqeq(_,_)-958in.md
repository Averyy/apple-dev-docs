# ==(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator

Returns a Boolean value indicating whether the corresponding components of two tuples are equal.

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
func == (lhs: (), rhs: ()) -> Bool
```

## Discussion

All arity zero tuples are equal.

## Parameters

- `lhs`: An empty tuple.
- `rhs`: An empty tuple.

## See Also

### Querying Runtime Values
- [struct Mirror](./mirror.md)
  A representation of the substructure and display style of an instance of any type.
- [struct ObjectIdentifier](./objectidentifier.md)
  A unique identifier for a class instance, actor instance, or metatype.
- [func type<T, Metatype>(of: borrowing T) -> Metatype](./type%28of%29.md)
  Returns the dynamic type of a value.
- [func != ((), ()) -> Bool](./noteq%28_,_%29-18co7.md)
  Returns a Boolean value indicating whether any corresponding components of the two tuples are not equal.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/==(_:_:)-958in)*