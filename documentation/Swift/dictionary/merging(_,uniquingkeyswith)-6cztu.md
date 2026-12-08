# merging(_:uniquingKeysWith:)

**Framework**: Swift  
**Kind**: method  
**Role**: Instance Method

Creates a dictionary by merging key-value pairs in a sequence into the dictionary, using a combining closure to determine the value for duplicate keys.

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
func merging<S, E>(_ other: S, uniquingKeysWith combine: (Value, Value) throws(E) -> Value) throws(E) -> [Key : Value] where S : Sequence, E : Error, S.Element == (Key, Value)
```

Available when `Key` conforms to `Hashable`.

## Return Value

A new dictionary with the combined keys and values of this dictionary and `other`.

## Discussion

Use the `combine` closure to select a value to use in the returned dictionary, or to combine existing and new values. As the key-value pairs are merged with the dictionary, the `combine` closure is called with the current and new values for any duplicate keys that are encountered.

This example shows how to choose the current or new values for any duplicate keys:

```swift
let dictionary = ["a": 1, "b": 2]
let newKeyValues = zip(["a", "b"], [3, 4])

let keepingCurrent = dictionary.merging(newKeyValues) { (current, _) in current }
// ["b": 2, "a": 1]
let replacingCurrent = dictionary.merging(newKeyValues) { (_, new) in new }
// ["b": 4, "a": 3]
```

## Parameters

- `other`: A sequence of key-value pairs.
- `combine`: A closure that takes the current and new values for any duplicate keys. The closure returns the desired value for the final dictionary.

## See Also

### Adding Keys and Values
- [func updateValue(Value, forKey: Key) -> Value?](./updatevalue%28_,forkey%29.md)
  Updates the value stored in the dictionary for the given key, or adds a new key-value pair if the key does not exist.
- [func merge<S, E>(S, uniquingKeysWith: (Value, Value) throws(E) -> Value) throws(E)](./merge%28_,uniquingkeyswith%29-84ffe.md)
  Merges the key-value pairs in the given sequence into the dictionary, using a combining closure to determine the value for any duplicate keys.
- [func merge<E>([Key : Value], uniquingKeysWith: (Value, Value) throws(E) -> Value) throws(E)](./merge%28_,uniquingkeyswith%29-1u8be.md)
  Merges the given dictionary into this dictionary, using a combining closure to determine the value for any duplicate keys.
- [func merging<E>([Key : Value], uniquingKeysWith: (Value, Value) throws(E) -> Value) throws(E) -> [Key : Value]](./merging%28_,uniquingkeyswith%29-4vrqz.md)
  Creates a dictionary by merging the given dictionary into this dictionary, using a combining closure to determine the value for duplicate keys.
- [func reserveCapacity(Int)](./reservecapacity%28_%29.md)
  Reserves enough space to store the specified number of key-value pairs.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/dictionary/merging(_:uniquingkeyswith:)-6cztu)*