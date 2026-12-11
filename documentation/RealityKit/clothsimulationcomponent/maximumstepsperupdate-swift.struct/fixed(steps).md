# fixed(steps:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Type Method

A fixed maximum number of steps per update is manually configured.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
static func fixed(steps: Int) -> ClothSimulationComponent.MaximumStepsPerUpdate
```

## Return Value

A fixed maximum-steps-per-update configuration.

## Parameters

- `steps`: The maximum number of time steps to process per update. Clamped to a minimum of 1.

## See Also

### Creating a step limit
- [static var automatic: ClothSimulationComponent.MaximumStepsPerUpdate](./automatic.md)
  A dynamic maximum number of steps per update is automatically configured throughout runtime based on target platform.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothsimulationcomponent/maximumstepsperupdate-swift.struct/fixed(steps:))*