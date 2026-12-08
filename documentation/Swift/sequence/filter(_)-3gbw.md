# filter(_:)

**Framework**: Swift  
**Kind**: method  
**Role**: Instance Method

Returns an array containing, in order, the elements of the sequence that satisfy the given predicate.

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
func filter<E>(_ isIncluded: (Self.Element) throws(E) -> Bool) throws(E) -> [Self.Element] where E : Error
```

## Return Value

An array of the elements that `isIncluded` allowed.

## Discussion

In this example, `filter(_:)` is used to include only names shorter than five characters.

```swift
let cast = ["Vivien", "Marlon", "Kim", "Karl"]
let shortNames = cast.filter { $0.count < 5 }
print(shortNames)
// Prints "["Kim", "Karl"]"
```

> **Complexity**: O(*n*), where *n* is the length of the sequence.

## Parameters

- `isIncluded`: A closure that takes an element of the sequence as its argument and returns a Boolean value indicating whether the element should be included in the returned array.

## See Also

### Excluding Elements
- [func dropFirst(Int) -> DropFirstSequence<Self>](./dropfirst%28_%29.md)
  Returns a sequence containing all but the given number of initial elements.
- [func dropLast(Int) -> [Self.Element]](./droplast%28_%29.md)
  Returns a sequence containing all but the given number of final elements.
- [func drop(while: (Self.Element) throws -> Bool) rethrows -> DropWhileSequence<Self>](./drop%28while%29.md)
  Returns a sequence by skipping the initial, consecutive elements that satisfy the given predicate.
- [func filter(Predicate<Self.Element>) throws -> [Self.Element]](./filter%28_%29-8li9y.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/sequence/filter(_:)-3gbw)*