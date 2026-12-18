# RawIterator

**Framework**: Cxx  
**Kind**: associatedtype  
**Role**: Associated Type  
**Required**: Yes

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
associatedtype RawIterator : UnsafeCxxInputIterator where Self.RawIterator.DereferenceResult : _Pointer, Self.RawIterator.Pointee == Self.RawIterator.DereferenceResult.Pointee
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxiterable/rawiterator)*