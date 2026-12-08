# requiredThreadsPerThreadgroup

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property

The required number of threads per threadgroup for compute dispatches.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 26.0+
- visionOS 26.0+

## Declaration

```swift
var requiredThreadsPerThreadgroup: MTLSize { get set }
```

```objc
@property (nonatomic, readwrite) MTLSize requiredThreadsPerThreadgroup;
```

## Discussion

When you set this value, you are responsible for ensuring that the `threadsPerThreadgroup` argument of any compute dispatch matches it.

Setting this property is optional, except in cases where the pipeline uses *CooperativeTensors*.

This property’s default value is `0`, which disables its effect.

## See Also

### Configuring the compute execution environment
- [var computeFunctionDescriptor: MTL4FunctionDescriptor?](./computefunctiondescriptor.md)
  A descriptor representing the compute pipeline’s function.
- [var threadGroupSizeIsMultipleOfThreadExecutionWidth: Bool](./threadgroupsizeismultipleofthreadexecutionwidth.md)
  A boolean value indicating whether each dimension of the threadgroup size is a multiple of its corresponding thread execution width.
- [var maxTotalThreadsPerThreadgroup: Int](./maxtotalthreadsperthreadgroup.md)
  The maximum total number of threads that Metal can execute in a single threadgroup for the compute function.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtl4computepipelinedescriptor/requiredthreadsperthreadgroup)*