# staticLinkingDescriptor

**Framework**: Metal  
**Kind**: property  
**Role**: Instance Property

An object that contains information about functions to link to the compute pipeline.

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
var staticLinkingDescriptor: MTL4StaticLinkingDescriptor? { get set }
```

```objc
@property (nonatomic, copy, nullable) MTL4StaticLinkingDescriptor * staticLinkingDescriptor;
```

## See Also

### Linking functions to the pipeline
- [var supportBinaryLinking: Bool](./supportbinarylinking.md)
  A boolean value indicating whether the compute pipeline supports linking binary functions.


---

*[View on Apple Developer](https://developer.apple.com/documentation/metal/mtl4computepipelinedescriptor/staticlinkingdescriptor)*