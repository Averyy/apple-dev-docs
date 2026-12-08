# maxTotalThreadsPerThreadgroup

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property

The maximum total number of threads that Metal can execute in a single threadgroup for the compute function.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 26.0+
- visionOS 26.0+

## Declaration

```swift
var maxTotalThreadsPerThreadgroup: Int { get set }
```

```objc
@property (nonatomic, readwrite) NSUInteger maxTotalThreadsPerThreadgroup;
```

## See Also

### Configuring the compute execution environment
- [var computeFunctionDescriptor: MTL4FunctionDescriptor?](./computefunctiondescriptor.md)
  A descriptor representing the compute pipeline’s function.
- [var threadGroupSizeIsMultipleOfThreadExecutionWidth: Bool](./threadgroupsizeismultipleofthreadexecutionwidth.md)
  A boolean value indicating whether each dimension of the threadgroup size is a multiple of its corresponding thread execution width.
- [var requiredThreadsPerThreadgroup: MTLSize](./requiredthreadsperthreadgroup.md)
  The required number of threads per threadgroup for compute dispatches.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtl4computepipelinedescriptor/maxtotalthreadsperthreadgroup)*