# withUnsafeTemporaryAllocation(byteCount:alignment:_:)

**Framework**: Swift  
**Kind**: func  
**Role**: Function

Provides scoped access to a raw buffer pointer with the specified byte count and alignment.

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
func withUnsafeTemporaryAllocation<R, E>(byteCount: Int, alignment: Int, _ body: (UnsafeMutableRawBufferPointer) throws(E) -> R) throws(E) -> R where E : Error, R : ~Copyable
```

## Return Value

Whatever is returned by `body`.

## Discussion

> **Throws**: Whatever is thrown by `body`.

This function is useful for cheaply allocating raw storage for a brief duration. Storage may be allocated on the heap or on the stack, depending on the required size and alignment.

When `body` is called, the contents of the buffer pointer passed to it are in an unspecified, uninitialized state. `body` is responsible for initializing the buffer pointer before it is used *and* for deinitializing it before returning, but deallocation is automatic.

The buffer pointer passed to `body` (as well as any pointers to elements in the buffer) must not escape. It will be deallocated when `body` returns and cannot be used afterward.

## Parameters

- `byteCount`: The number of bytes to temporarily allocate. `byteCount` must not be negative.
- `alignment`: The alignment of the new, temporary region of allocated memory, in bytes. `alignment` must be a whole power of 2.
- `body`: A closure to invoke and to which the allocated buffer pointer should be passed.

## See Also

### Memory Access
- [func withUnsafePointer<T, E, Result>(to: inout T, (UnsafePointer<T>) throws(E) -> Result) throws(E) -> Result](./withunsafepointer%28to,_%29-9fjn6.md)
  Invokes the given closure with a pointer to the given argument.
- [func withUnsafePointer<T, E, Result>(to: borrowing T, (UnsafePointer<T>) throws(E) -> Result) throws(E) -> Result](./withunsafepointer%28to,_%29-35wrn.md)
  Invokes the given closure with a pointer to the given argument.
- [func withUnsafeMutablePointer<T, E, Result>(to: inout T, (UnsafeMutablePointer<T>) throws(E) -> Result) throws(E) -> Result](./withunsafemutablepointer%28to,_%29.md)
  Calls the given closure with a mutable pointer to the given argument.
- [func withUnsafeBytes<T, E, Result>(of: inout T, (UnsafeRawBufferPointer) throws(E) -> Result) throws(E) -> Result](./withunsafebytes%28of,_%29-3ywhh.md)
  Invokes the given closure with a buffer pointer covering the raw bytes of the given argument.
- [func withUnsafeBytes<T, E, Result>(of: borrowing T, (UnsafeRawBufferPointer) throws(E) -> Result) throws(E) -> Result](./withunsafebytes%28of,_%29-5gesg.md)
  Invokes the given closure with a buffer pointer covering the raw bytes of the given argument.
- [func withUnsafeMutableBytes<T, E, Result>(of: inout T, (UnsafeMutableRawBufferPointer) throws(E) -> Result) throws(E) -> Result](./withunsafemutablebytes%28of,_%29.md)
  Invokes the given closure with a mutable buffer pointer covering the raw bytes of the given argument.
- [func withTemporaryAllocation<R, E>(byteCount: Int, alignment: Int, (inout OutputRawSpan) throws(E) -> R) throws(E) -> R](./withtemporaryallocation%28bytecount,alignment,_%29.md)
  Provides scoped access to an output raw span with the specified byte count and alignment.
- [func withTemporaryAllocation<T, R, E>(of: T.Type, capacity: Int, (inout OutputSpan<T>) throws(E) -> R) throws(E) -> R](./withtemporaryallocation%28of,capacity,_%29.md)
  Provides scoped access to an output span of the specified type and capacity.
- [func withUnsafeTemporaryAllocation<T, R, E>(of: T.Type, capacity: Int, (UnsafeMutableBufferPointer<T>) throws(E) -> R) throws(E) -> R](./withunsafetemporaryallocation%28of,capacity,_%29.md)
  Provides scoped access to a buffer pointer to memory of the specified type and with the specified capacity.
- [func swap<T>(inout T, inout T)](./swap%28_,_%29.md)
  Exchanges the values of the two arguments.
- [func exchange<T>(inout T, with: consuming T) -> T](./exchange%28_,with%29.md)
  Replaces the value of a mutable value with the supplied new value, returning the original.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/withunsafetemporaryallocation(bytecount:alignment:_:))*