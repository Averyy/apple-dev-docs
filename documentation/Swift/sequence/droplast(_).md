# dropLast(_:)

**Framework**: Swift  
**Kind**: method  
**Role**: Instance Method

Returns a sequence containing all but the given number of final elements.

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
func dropLast(_ k: Int = 1) -> [Self.Element]
```

## Return Value

A sequence leaving off the specified number of elements.

## Discussion

The sequence must be finite. If the number of elements to drop exceeds the number of elements in the sequence, the result is an empty sequence.

```swift
let numbers = [1, 2, 3, 4, 5]
print(numbers.dropLast(2))
// Prints "[1, 2, 3]"
print(numbers.dropLast(10))
// Prints "[]"
```

> **Complexity**: O(*n*), where *n* is the length of the sequence.

## Parameters

- `k`: The number of elements to drop off the end of the sequence. `k` must be greater than or equal to zero.

## See Also

### Excluding Elements
- [func dropFirst(Int) -> DropFirstSequence<Self>](./dropfirst%28_%29.md)
  Returns a sequence containing all but the given number of initial elements.
- [func drop(while: (Self.Element) throws -> Bool) rethrows -> DropWhileSequence<Self>](./drop%28while%29.md)
  Returns a sequence by skipping the initial, consecutive elements that satisfy the given predicate.
- [func filter(Predicate<Self.Element>) throws -> [Self.Element]](./filter%28_%29-8li9y.md)
- [func filter<E>((Self.Element) throws(E) -> Bool) throws(E) -> [Self.Element]](./filter%28_%29-3gbw.md)
  Returns an array containing, in order, the elements of the sequence that satisfy the given predicate.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/sequence/droplast(_:))*