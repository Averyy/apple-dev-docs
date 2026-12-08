# threadGroupSizeIsMultipleOfThreadExecutionWidth

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property

A Boolean value that indicates whether the threadgroup size is always a multiple of the thread execution width.

**Availability**:
- iOS 9.0+
- iPadOS 9.0+
- Mac Catalyst 13.1+
- macOS 10.11+
- tvOS 9.0+
- visionOS 1.0+

## Declaration

```swift
var threadGroupSizeIsMultipleOfThreadExecutionWidth: Bool { get set }
```

```objc
@property (nonatomic, readwrite) BOOL threadGroupSizeIsMultipleOfThreadExecutionWidth;
```

## Discussion

> ⚠️ **Warning**:  When this configuration value is `true` and the threadgroup size isn’t a multiple of thread execution width, the compute pass’s execution results are undefined.

If you can guarantee that the threadgroup size used by all compute commands in this pipeline is a multiple of [`threadExecutionWidth`](../mtlcomputepipelinestate/threadexecutionwidth.md), set this property to `true` to take advantage of additional Metal optimizations.

The default value is `false`.

## See Also

### Configuring the compute execution environment
- [var computeFunction: (any MTLFunction)?](./computefunction.md)
  The compute kernel the pipeline calls.
- [var maxTotalThreadsPerThreadgroup: Int](./maxtotalthreadsperthreadgroup.md)
  A property that limits the number of threads you can dispatch in a threadgroup for the compute function.
- [var requiredThreadsPerThreadgroup: MTLSize](./requiredthreadsperthreadgroup.md)
- [var maxCallStackDepth: Int](./maxcallstackdepth.md)
  The maximum call stack depth for indirect function calls in compute shaders.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlcomputepipelinedescriptor/threadgroupsizeismultipleofthreadexecutionwidth)*