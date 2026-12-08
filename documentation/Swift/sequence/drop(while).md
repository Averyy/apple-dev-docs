# drop(while:)

**Framework**: Swift  
**Kind**: method  
**Role**: Instance Method

Returns a sequence by skipping the initial, consecutive elements that satisfy the given predicate.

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
func drop(while predicate: (Self.Element) throws -> Bool) rethrows -> DropWhileSequence<Self>
```

## Return Value

A sequence starting after the initial, consecutive elements that satisfy `predicate`.

## Discussion

The following example uses the `drop(while:)` method to skip over the positive numbers at the beginning of the `numbers` array. The result begins with the first element of `numbers` that does not satisfy `predicate`.

```swift
let numbers = [3, 7, 4, -2, 9, -6, 10, 1]
let startingWithNegative = numbers.drop(while: { $0 > 0 })
// startingWithNegative == [-2, 9, -6, 10, 1]
```

If `predicate` matches every element in the sequence, the result is an empty sequence.

> **Complexity**: O(*k*), where *k* is the number of elements to drop from the beginning of the sequence.

## Parameters

- `predicate`: A closure that takes an element of the sequence as its argument and returns a Boolean value indicating whether the element should be included in the result.

## See Also

### Excluding Elements
- [func dropFirst(Int) -> DropFirstSequence<Self>](./dropfirst%28_%29.md)
  Returns a sequence containing all but the given number of initial elements.
- [func dropLast(Int) -> [Self.Element]](./droplast%28_%29.md)
  Returns a sequence containing all but the given number of final elements.
- [func filter(Predicate<Self.Element>) throws -> [Self.Element]](./filter%28_%29-8li9y.md)
- [func filter<E>((Self.Element) throws(E) -> Bool) throws(E) -> [Self.Element]](./filter%28_%29-3gbw.md)
  Returns an array containing, in order, the elements of the sequence that satisfy the given predicate.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/sequence/drop(while:))*