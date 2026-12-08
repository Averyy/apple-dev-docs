# init(_:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer

Constructs an Array with the elements of a DataColumn.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 10.14+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
init(_ column: MLDataColumn<Element>)
```

Available when `Element` conforms to `MLDataValueConvertible`.

## See Also

### Converting Between Arrays and Create ML Types
- [init(MLUntypedColumn)](./init%28_%29-86ka8.md)
  Constructs an Array with the elements of an MLUntypedColumn.
- [init(from: any Decoder) throws](./init%28from%29.md)
  Creates a new array by decoding from the given decoder.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/array/init(_:)-2ln1a)*