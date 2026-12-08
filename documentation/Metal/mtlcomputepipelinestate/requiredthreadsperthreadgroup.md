# requiredThreadsPerThreadgroup

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 26.0+
- visionOS 26.0+

## Declaration

```swift
var requiredThreadsPerThreadgroup: MTLSize { get }
```

```objc
@property (readonly) MTLSize requiredThreadsPerThreadgroup;
```

## Discussion

The required size of every compute threadgroup.

## See Also

### Checking threadgroup attributes
- [var maxTotalThreadsPerThreadgroup: Int](./maxtotalthreadsperthreadgroup.md)
  The maximum number of threads in a threadgroup that you can dispatch to the pipeline.
- [var threadExecutionWidth: Int](./threadexecutionwidth.md)
  The number of threads that the GPU executes simultaneously.
- [var staticThreadgroupMemoryLength: Int](./staticthreadgroupmemorylength.md)
  The length, in bytes, of statically allocated threadgroup memory.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtlcomputepipelinestate/requiredthreadsperthreadgroup)*