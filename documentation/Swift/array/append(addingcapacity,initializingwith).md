# append(addingCapacity:initializingWith:)

**Framework**: Swift  
**Kind**: method  
**Role**: Instance Method

Grows the array to have enough capacity for the specified number of elements, then calls the closure with an output span covering the array’s uninitialized memory.

**Availability**:
- iOS 12.2+
- iPadOS 12.2+
- Mac Catalyst 12.2+
- macOS 10.14.4+
- tvOS 12.2+
- visionOS 1.0+
- watchOS 5.2+

## Declaration

```swift
mutating func append<E>(addingCapacity uninitializedCount: Int, initializingWith initializer: @_lifetime(span: copy span) (inout OutputSpan<Element>) throws(E) -> Void) throws(E) where E : Error
```

## Discussion

Inside the closure, initialize elements by appending to `span`. It ensures safety by keeping track of the initialization state of the memory At the end of the closure, `span`’s `count` elements will have been appended to the array.

If the closure throws an error, the items appended until that point will remain in the array.

## Parameters

- `uninitializedCount`: The number of new elements the array should have space for.
- `initializer`: A closure that initializes new elements.

  - Parameters:

    - span: An `OutputSpan` covering uninitialized memory with space for the specified number of additional elements.

## See Also

### Adding Elements
- [func append(Element)](./append%28_%29.md)
  Adds a new element at the end of the array.
- [func insert(Element, at: Int)](./insert%28_,at%29.md)
  Inserts a new element at the specified position.
- [func insert<C>(contentsOf: C, at: Self.Index)](./insert%28contentsof,at%29.md)
  Inserts the elements of a sequence into the collection at the specified position.
- [func replaceSubrange<C>(Range<Int>, with: C)](./replacesubrange%28_,with%29.md)
  Replaces a range of elements with the elements in the specified collection.
- [func replaceSubrange<C, R>(R, with: C)](./replacesubrange%28_,with%29-7293p.md)
  Replaces the specified subrange of elements with the given collection.
- [func reserveCapacity(Int)](./reservecapacity%28_%29.md)
  Reserves enough space to store the specified number of elements.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/array/append(addingcapacity:initializingwith:))*