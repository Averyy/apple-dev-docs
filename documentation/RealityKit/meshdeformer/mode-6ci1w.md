# mode

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

specify which `deform` function will be called, default implementation is provided

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var mode: MeshDeformerExecutionMode { get }
```

## Default Implementations

### MeshDeformer Implementations
- [static var mode: MeshDeformerExecutionMode](./mode-61otn.md)
  defaults to `.gpu`
- [var mode: MeshDeformerExecutionMode](./mode-99czy.md)
  defaults to returning static mode

## See Also

### Specifying the execution mode
- [static var mode: MeshDeformerExecutionMode](./mode-v9mj.md)
  specify which `deform` function will be called, default implementation is provided


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/meshdeformer/mode-6ci1w)*