# threadExecutionWidth

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The number of threads that the GPU executes simultaneously.

**Availability**:
- iOS 8.0+
- iPadOS 8.0+
- Mac Catalyst 13.1+
- macOS 10.11+
- tvOS
- visionOS 1.0+

## Declaration

```swift
var threadExecutionWidth: Int { get }
```

```objc
@property (readonly) NSUInteger threadExecutionWidth;
```

## Mentions

- [Calculating threadgroup and grid sizes](../calculating-threadgroup-and-grid-sizes.md)
- [Creating threads and threadgroups](../creating-threads-and-threadgroups.md)

## Discussion

For better performance, when dispatching a compute command, make the number of threads in the threadgroup a multiple of `threadExecutionWidth`.

See [Creating threads and threadgroups](../creating-threads-and-threadgroups.md) and [Calculating threadgroup and grid sizes](../calculating-threadgroup-and-grid-sizes.md) for more information on aligning data, thread width, and threadgroup size.

## See Also

### Checking threadgroup attributes
- [var maxTotalThreadsPerThreadgroup: Int](./maxtotalthreadsperthreadgroup.md)
  The maximum number of threads in a threadgroup that you can dispatch to the pipeline.
- [var staticThreadgroupMemoryLength: Int](./staticthreadgroupmemorylength.md)
  The length, in bytes, of statically allocated threadgroup memory.
- [var requiredThreadsPerThreadgroup: MTLSize](./requiredthreadsperthreadgroup.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlcomputepipelinestate/threadexecutionwidth)*