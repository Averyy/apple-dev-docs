# init(stringLiteral:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer

Creates an instance initialized to the given string value.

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
init(stringLiteral value: String)
```

## Discussion

Do not call this initializer directly. It is used by the compiler when you initialize a string using a string literal. For example:

```swift
let nextStop = "Clark & Lake"
```

This assignment to the `nextStop` constant calls this string literal initializer behind the scenes.

## See Also

### Infrequently Used Functionality
- [func index(of: Self.Element) -> Self.Index?](./index%28of%29.md)
  Returns the first index where the specified value appears in the collection.
- [init(NSString)](./init%28_%29-5a5lw.md)
- [init(stringInterpolation: DefaultStringInterpolation)](./init%28stringinterpolation%29.md)
  Creates a new instance from an interpolated string literal.
- [init(unicodeScalarLiteral: Self.ExtendedGraphemeClusterLiteralType)](./init%28unicodescalarliteral%29.md)
- [init(extendedGraphemeClusterLiteral: Self.StringLiteralType)](./init%28extendedgraphemeclusterliteral%29.md)
- [var customPlaygroundQuickLook: _PlaygroundQuickLook](./customplaygroundquicklook.md)
  A custom playground Quick Look for the `String` instance.
- [func withContiguousStorageIfAvailable<R>((UnsafeBufferPointer<Self.Element>) throws -> R) rethrows -> R?](./withcontiguousstorageifavailable%28_%29.md)
  Executes a closure on the sequence’s contiguous storage.
- [init(cString: inout CChar)](./init%28cstring%29-1gatt.md)
- [init(cString: inout UInt8)](./init%28cstring%29-295hy.md)
- [init(cString: String)](./init%28cstring%29-cgw2.md)
- [init<Encoding>(decodingCString: String, as: Encoding.Type)](./init%28decodingcstring,as%29-2zmjc.md)
- [init<Encoding>(decodingCString: inout Encoding.CodeUnit, as: Encoding.Type)](./init%28decodingcstring,as%29-534rp.md)
- [init?(validatingCString: inout CChar)](./init%28validatingcstring%29-1x5p0.md)
- [init?(validatingCString: String)](./init%28validatingcstring%29-7gjlg.md)
- [typealias IndexDistance](./indexdistance.md)
  A type that represents the number of steps between two `String.Index` values, where one value is reachable from the other.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/string/init(stringliteral:))*