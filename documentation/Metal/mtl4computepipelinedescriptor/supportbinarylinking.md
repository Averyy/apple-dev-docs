# supportBinaryLinking

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property

A boolean value indicating whether the compute pipeline supports linking binary functions.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- tvOS 26.0+
- visionOS 26.0+

## Declaration

```swift
var supportBinaryLinking: Bool { get set }
```

```objc
@property (nonatomic, readwrite) BOOL supportBinaryLinking;
```

## See Also

### Linking functions to the pipeline
- [var staticLinkingDescriptor: MTL4StaticLinkingDescriptor?](./staticlinkingdescriptor.md)
  An object that contains information about functions to link to the compute pipeline.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtl4computepipelinedescriptor/supportbinarylinking)*