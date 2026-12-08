# computeFunctionDescriptor

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property

A descriptor representing the compute pipeline’s function.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 26.0+
- visionOS 26.0+

## Declaration

```swift
@NSCopying
var computeFunctionDescriptor: MTL4FunctionDescriptor? { get set }
```

```objc
@property (nonatomic, copy, readwrite, nullable) MTL4FunctionDescriptor * computeFunctionDescriptor;
```

## Discussion

You don’t assign instances of [`MTL4FunctionDescriptor`](../mtl4functiondescriptor.md) to this property directly, instead assign an instance of one of its subclasses, such as [`MTL4LibraryFunctionDescriptor`](../mtl4libraryfunctiondescriptor.md), which represents a function from a Metal library.

## See Also

### Configuring the compute execution environment
- [var threadGroupSizeIsMultipleOfThreadExecutionWidth: Bool](./threadgroupsizeismultipleofthreadexecutionwidth.md)
  A boolean value indicating whether each dimension of the threadgroup size is a multiple of its corresponding thread execution width.
- [var maxTotalThreadsPerThreadgroup: Int](./maxtotalthreadsperthreadgroup.md)
  The maximum total number of threads that Metal can execute in a single threadgroup for the compute function.
- [var requiredThreadsPerThreadgroup: MTLSize](./requiredthreadsperthreadgroup.md)
  The required number of threads per threadgroup for compute dispatches.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtl4computepipelinedescriptor/computefunctiondescriptor)*