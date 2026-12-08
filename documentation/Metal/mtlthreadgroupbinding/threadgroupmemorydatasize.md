# threadgroupMemoryDataSize

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The size, in bytes, of each element in threadgroup memory.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
var threadgroupMemoryDataSize: Int { get }
```

```objc
@property (readonly) NSUInteger threadgroupMemoryDataSize;
```

## Discussion

This value is `sizeof(T)` for a parameter such as `threadgroup T *argName`.

## See Also

### Inspecting the threadgroup memory layout
- [var threadgroupMemoryAlignment: Int](./threadgroupmemoryalignment.md)
  The alignment, in bytes, of each element in threadgroup memory.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlthreadgroupbinding/threadgroupmemorydatasize)*