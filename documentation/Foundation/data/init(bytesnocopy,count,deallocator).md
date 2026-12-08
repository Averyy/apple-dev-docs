# init(bytesNoCopy:count:deallocator:)

**Framework**: Foundation  
**Kind**: init  
**Role**: Initializer

Creates a data buffer with memory content without copying the bytes.

**Availability**:
- iOS 8.0+
- iPadOS 8.0+
- Mac Catalyst 8.0+
- macOS 10.10+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
init(bytesNoCopy bytes: UnsafeMutableRawPointer, count: Int, deallocator: Data.Deallocator)
```

## Discussion

If the result is mutated and is not a unique reference, then the `Data` will still follow copy-on-write semantics. In this case, the copy will use its own deallocator. Therefore, it is usually best to only use this initializer when you either enforce immutability with `let` or ensure that no other references to the underlying data are formed.

## Parameters

- `bytes`: A pointer to the bytes.
- `count`: The size of the bytes.
- `deallocator`: Specifies the mechanism to free the indicated buffer, or `.none`.

## See Also

### Creating Populated Data
- [init()](./init%28%29.md)
  Creates an empty data buffer.
- [init(Data)](./init%28_%29-53ewf.md)
- [init(some ContiguousBytes & Sequence<UInt8>)](./init%28_%29-2r3sw.md)
- [init<SourceType>(buffer: UnsafeBufferPointer<SourceType>)](./init%28buffer%29-75sng.md)
  Creates a data buffer with copied memory content using a buffer pointer.
- [init<SourceType>(buffer: UnsafeMutableBufferPointer<SourceType>)](./init%28buffer%29-6xgv4.md)
  Creates a data buffer with copied memory content using a mutable buffer pointer.
- [init(bytes: UnsafeRawPointer, count: Int)](./init%28bytes,count%29.md)
  Creates data with copied memory content.
- [init(capacity: Int)](./init%28capacity%29.md)
  Creates an empty data buffer of a specified size.
- [init(count: Int)](./init%28count%29.md)
  Creates a new data buffer with the specified count of zeroed bytes.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/data/init(bytesnocopy:count:deallocator:))*