# threadgroupMemoryAlignment

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The alignment, in bytes, of each element in threadgroup memory.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+

## Declaration

```swift
var threadgroupMemoryAlignment: Int { get }
```

```objc
@property (readonly) NSUInteger threadgroupMemoryAlignment;
```

## Discussion

This value is the alignment of the element type `T` for a parameter such as `threadgroup T *argName`.

## See Also

### Inspecting the threadgroup memory layout
- [var threadgroupMemoryDataSize: Int](./threadgroupmemorydatasize.md)
  The size, in bytes, of each element in threadgroup memory.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlthreadgroupbinding/threadgroupmemoryalignment)*