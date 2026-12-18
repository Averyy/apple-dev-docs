# SubSequence

**Framework**: Cxx  
**Kind**: associatedtype  
**Role**: Associated Type  
**Required**: Yes

A collection representing a contiguous subrange of this collection’s elements. The subsequence shares indices with the original collection.

## Declaration

```swift
associatedtype SubSequence = Slice<Self>
```

## Discussion

The default subsequence type for collections that don’t define their own is `Slice`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxrandomaccesscollection/subsequence)*