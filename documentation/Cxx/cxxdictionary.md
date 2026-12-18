# CxxDictionary

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

A C++ type that represents a dictionary.

## Declaration

```swift
protocol CxxDictionary<Key, Value> : ExpressibleByDictionaryLiteral
```

## Overview

C++ standard library types such as `std::map` and `std::unordered_map` conform to this protocol.

## Topics

### Associated Types
- [associatedtype Element : CxxPair](./cxxdictionary/element.md)
- [associatedtype InsertionResult](./cxxdictionary/insertionresult.md)
- [associatedtype Key](./cxxdictionary/key.md)
  The key type of a dictionary literal.
- [associatedtype RawIterator : UnsafeCxxInputIterator](./cxxdictionary/rawiterator.md)
- [associatedtype RawMutableIterator : UnsafeCxxMutableInputIterator](./cxxdictionary/rawmutableiterator.md)
- [associatedtype Size : BinaryInteger](./cxxdictionary/size.md)
- [associatedtype Value](./cxxdictionary/value.md)
  The value type of a dictionary literal.
### Initializers
- [init()](./cxxdictionary/init%28%29.md)
- [init(Dictionary<Self.Key, Self.Value>)](./cxxdictionary/init%28_%29.md)
  Creates a C++ map containing the elements of a Swift Dictionary.
- [init<S>(grouping: S, by: (S.Element) throws -> Self.Key) rethrows](./cxxdictionary/init%28grouping,by%29.md)
### Instance Methods
- [func compactMapValues<E>((Self.Value) throws(E) -> Self.Value?) throws(E) -> Self](./cxxdictionary/compactmapvalues%28_%29-218g4.md)
- [func compactMapValues<R, E>((Self.Value) throws(E) -> R.Value?) throws(E) -> R](./cxxdictionary/compactmapvalues%28_%29-9wz36.md)
- [func erase(Self.Key) -> Self.Size](./cxxdictionary/erase%28_%29.md)
  Do not implement this function manually in Swift.
- [func filter((Self.Key, Self.Value) throws -> Bool) rethrows -> Self](./cxxdictionary/filter%28_%29.md)
- [func mapValues<R, E>((Self.Value) throws(E) -> R.Value) throws(E) -> R](./cxxdictionary/mapvalues%28_%29-46s22.md)
- [func mapValues<E>((Self.Value) throws(E) -> Self.Value) throws(E) -> Self](./cxxdictionary/mapvalues%28_%29-9bek8.md)
- [func merge<E>(Dictionary<Self.Key, Self.Value>, uniquingKeysWith: (Self.Value, Self.Value) throws(E) -> Self.Value) throws(E)](./cxxdictionary/merge%28_,uniquingkeyswith%29-5agb4.md)
- [func merge<T, E>(T, uniquingKeysWith: (Self.Value, Self.Value) throws(E) -> Self.Value) throws(E)](./cxxdictionary/merge%28_,uniquingkeyswith%29-7h62.md)
- [func merge<S, E>(S, uniquingKeysWith: (Self.Value, Self.Value) throws(E) -> Self.Value) throws(E)](./cxxdictionary/merge%28_,uniquingkeyswith%29-885ha.md)
- [func merging<T, E>(T, uniquingKeysWith: (Self.Value, Self.Value) throws(E) -> Self.Value) throws(E) -> Self](./cxxdictionary/merging%28_,uniquingkeyswith%29-2gsmu.md)
- [func merging<S, E>(S, uniquingKeysWith: (Self.Value, Self.Value) throws(E) -> Self.Value) throws(E) -> Self](./cxxdictionary/merging%28_,uniquingkeyswith%29-5ehky.md)
- [func merging<E>(Dictionary<Self.Key, Self.Value>, uniquingKeysWith: (Self.Value, Self.Value) throws(E) -> Self.Value) throws(E) -> Self](./cxxdictionary/merging%28_,uniquingkeyswith%29-6epld.md)
- [func removeValue(forKey: Self.Key) -> Self.Value?](./cxxdictionary/removevalue%28forkey%29.md)
### Subscripts
- [subscript(Self.Key) -> Self.Value?](./cxxdictionary/subscript%28_%29.md)
- [subscript(Self.Key, default _: @autoclosure () -> Self.Value) -> Self.Value](./cxxdictionary/subscript%28_,default%29.md)
### Default Implementations
- [ExpressibleByDictionaryLiteral Implementations](./cxxdictionary/expressiblebydictionaryliteral-implementations.md)

## Relationships

### Inherits From
- [ExpressibleByDictionaryLiteral](../Swift/expressiblebydictionaryliteral.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxdictionary)*