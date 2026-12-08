# threadGroupSizeIsMultipleOfThreadExecutionWidth

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property

A boolean value indicating whether each dimension of the threadgroup size is a multiple of its corresponding thread execution width.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 26.0+
- visionOS 26.0+

## Declaration

```swift
var threadGroupSizeIsMultipleOfThreadExecutionWidth: Bool { get set }
```

```objc
@property (nonatomic, readwrite) BOOL threadGroupSizeIsMultipleOfThreadExecutionWidth;
```

## See Also

### Configuring the compute execution environment
- [var computeFunctionDescriptor: MTL4FunctionDescriptor?](./computefunctiondescriptor.md)
  A descriptor representing the compute pipeline’s function.
- [var maxTotalThreadsPerThreadgroup: Int](./maxtotalthreadsperthreadgroup.md)
  The maximum total number of threads that Metal can execute in a single threadgroup for the compute function.
- [var requiredThreadsPerThreadgroup: MTLSize](./requiredthreadsperthreadgroup.md)
  The required number of threads per threadgroup for compute dispatches.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtl4computepipelinedescriptor/threadgroupsizeismultipleofthreadexecutionwidth)*