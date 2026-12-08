# MTLVisibilityResultMode.boolean

**Framework**: Metal  
**Kind**: case  
**Role**: Case

The result records whether any samples passed depth and stencil tests.

**Availability**:
- iOS 8.0+
- iPadOS 8.0+
- Mac Catalyst 13.1+
- macOS 10.11+
- tvOS
- visionOS 1.0+

## Declaration

```swift
case boolean
```

```c
MTLVisibilityResultModeBoolean
```

## Discussion

The GPU writes a 64-bit integer to the visibility result buffer that is nonzero if at least one fragment passed depth and stencil tests, and zero if no fragments passed the tests.

> ❗ **Important**: Test the result for a nonzero value instead of comparing it to `1`, because the GPU may write another nonzero integer to indicate when a fragment passes.

## See Also

### Result modes
- [MTLVisibilityResultMode.disabled](./disabled.md)
  The result doesn’t contain any data because visibility testing was disabled.
- [MTLVisibilityResultMode.counting](./counting.md)
  The result records how many samples passed depth and stencil tests.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlvisibilityresultmode/boolean)*