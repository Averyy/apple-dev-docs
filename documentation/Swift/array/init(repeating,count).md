# init(repeating:count:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer

Creates a new array containing the specified number of a single, repeated value.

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
init(repeating repeatedValue: Element, count: Int)
```

## Discussion

Here’s an example of creating an array initialized with five strings containing the letter *Z*.

```swift
let fiveZs = Array(repeating: "Z", count: 5)
print(fiveZs)
// Prints "["Z", "Z", "Z", "Z", "Z"]"
```

## Parameters

- `repeatedValue`: The element to repeat.
- `count`: The number of times to repeat the value passed in the `repeating` parameter. `count` must be zero or greater.

## See Also

### Creating an Array
- [init()](./init%28%29.md)
  Creates a new, empty array.
- [init<S>(S)](./init%28_%29-1ip9h.md)
  Creates a new instance of a collection containing the elements of a sequence.
- [init<S>(S)](./init%28_%29-236cl.md)
  Creates an array containing the elements of a sequence.
- [init<E>(capacity: Int, initializingWith: (inout OutputSpan<Element>) throws(E) -> Void) throws(E)](./init%28capacity,initializingwith%29.md)
  Creates an array with the specified capacity, and then calls the given closure with an output span covering the array’s uninitialized memory.
- [init<E>(unsafeUninitializedCapacity: Int, initializingWith: (inout UnsafeMutableBufferPointer<Element>, inout Int) throws(E) -> Void) throws(E)](./init%28unsafeuninitializedcapacity,initializingwith%29.md)
  Creates an array with the specified capacity, and then calls the given closure with a buffer covering the array’s uninitialized memory.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/array/init(repeating:count:))*