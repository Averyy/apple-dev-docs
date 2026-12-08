# init(unsafeUninitializedCapacity:initializingWith:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer

Creates an array with the specified capacity, and then calls the given closure with a buffer covering the array’s uninitialized memory.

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
init<E>(unsafeUninitializedCapacity: Int, initializingWith initializer: (inout UnsafeMutableBufferPointer<Element>, inout Int) throws(E) -> Void) throws(E) where E : Error
```

## Discussion

Inside the closure, set the `initializedCount` parameter to the number of elements that are initialized by the closure. The memory in the range `buffer[0..<initializedCount]` must be initialized at the end of the closure’s execution, and the memory in the range `buffer[initializedCount...]` must be uninitialized. This postcondition must hold even if the `initializer` closure throws an error.

> **Note**: While the resulting array may have a capacity larger than the requested amount, the buffer passed to the closure will cover exactly the requested number of elements.

## Parameters

- `unsafeUninitializedCapacity`: The number of elements to allocate space for in the new array.
- `initializer`: A closure that initializes elements and sets the count of the new array.

  - Parameters:

    - buffer: A buffer covering uninitialized memory with room for the specified number of elements.
    - initializedCount: The count of initialized elements in the array, which begins as zero. Set `initializedCount` to the number of elements you initialize.

## See Also

### Creating an Array
- [init()](./init%28%29.md)
  Creates a new, empty array.
- [init<S>(S)](./init%28_%29-1ip9h.md)
  Creates a new instance of a collection containing the elements of a sequence.
- [init<S>(S)](./init%28_%29-236cl.md)
  Creates an array containing the elements of a sequence.
- [init(repeating: Element, count: Int)](./init%28repeating,count%29.md)
  Creates a new array containing the specified number of a single, repeated value.
- [init<E>(capacity: Int, initializingWith: (inout OutputSpan<Element>) throws(E) -> Void) throws(E)](./init%28capacity,initializingwith%29.md)
  Creates an array with the specified capacity, and then calls the given closure with an output span covering the array’s uninitialized memory.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/array/init(unsafeuninitializedcapacity:initializingwith:))*