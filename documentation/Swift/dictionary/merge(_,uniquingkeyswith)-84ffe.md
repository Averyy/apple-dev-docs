# merge(_:uniquingKeysWith:)

**Framework**: Swift  
**Kind**: method  
**Role**: Instance Method

Merges the key-value pairs in the given sequence into the dictionary, using a combining closure to determine the value for any duplicate keys.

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
mutating func merge<S, E>(_ other: S, uniquingKeysWith combine: (Value, Value) throws(E) -> Value) throws(E) where S : Sequence, E : Error, S.Element == (Key, Value)
```

Available when `Key` conforms to `Hashable`.

## Discussion

Use the `combine` closure to select a value to use in the updated dictionary, or to combine existing and new values. As the key-value pairs are merged with the dictionary, the `combine` closure is called with the current and new values for any duplicate keys that are encountered.

This example shows how to choose the current or new values for any duplicate keys:

```swift
var dictionary = ["a": 1, "b": 2]

// Keeping existing value for key "a":
dictionary.merge(zip(["a", "c"], [3, 4])) { (current, _) in current }
// ["b": 2, "a": 1, "c": 4]

// Taking the new value for key "a":
dictionary.merge(zip(["a", "d"], [5, 6])) { (_, new) in new }
// ["b": 2, "a": 5, "c": 4, "d": 6]
```

## Parameters

- `other`: A sequence of key-value pairs.
- `combine`: A closure that takes the current and new values for any duplicate keys. The closure returns the desired value for the final dictionary.

## See Also

### Adding Keys and Values
- [func updateValue(Value, forKey: Key) -> Value?](./updatevalue%28_,forkey%29.md)
  Updates the value stored in the dictionary for the given key, or adds a new key-value pair if the key does not exist.
- [func merge<E>([Key : Value], uniquingKeysWith: (Value, Value) throws(E) -> Value) throws(E)](./merge%28_,uniquingkeyswith%29-1u8be.md)
  Merges the given dictionary into this dictionary, using a combining closure to determine the value for any duplicate keys.
- [func merging<S, E>(S, uniquingKeysWith: (Value, Value) throws(E) -> Value) throws(E) -> [Key : Value]](./merging%28_,uniquingkeyswith%29-6cztu.md)
  Creates a dictionary by merging key-value pairs in a sequence into the dictionary, using a combining closure to determine the value for duplicate keys.
- [func merging<E>([Key : Value], uniquingKeysWith: (Value, Value) throws(E) -> Value) throws(E) -> [Key : Value]](./merging%28_,uniquingkeyswith%29-4vrqz.md)
  Creates a dictionary by merging the given dictionary into this dictionary, using a combining closure to determine the value for duplicate keys.
- [func reserveCapacity(Int)](./reservecapacity%28_%29.md)
  Reserves enough space to store the specified number of key-value pairs.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/dictionary/merge(_:uniquingkeyswith:)-84ffe)*