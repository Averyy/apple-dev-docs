# makeIterator()

**Framework**: Cxx  
**Kind**: method  
**Role**: Instance Method

Returns an iterator over the elements of this C++ container.

## Declaration

```swift
func makeIterator() -> CxxIterator<Self>
```

## Discussion

> **Complexity**: O(*n*), where *n* is the number of elements in the C++ container when each element is copied in O(1). Note that this might not be true for certain C++ types, e.g. those with a custom copy constructor that performs additional logic.


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxsequence/makeiterator())*