# forEach(_:)

**Framework**: XPC  
**Kind**: method  
**Role**: Instance Method

Calls the given closure with each element in the array in the same order as a for-in loop.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS
- watchOS 9.0+

## Declaration

```swift
func forEach(_ body: (XPCArray.IndexValuePair) throws -> Void) rethrows
```

## Parameters

- `body`: A closure that takes an element of the array as a parameter.

## See Also

### Iterating over an array’s elements
- [func forEach((Int, xpc_object_t) throws -> Void) rethrows](./foreach%28_%29-2ib8a.md)
  Calls the given closure with an index and element of the array in the same order as a for-in loop.


---

*[View on Apple Developer](https://developer.apple.com/documentation/xpc/xpcarray/foreach(_:)-6obs3)*