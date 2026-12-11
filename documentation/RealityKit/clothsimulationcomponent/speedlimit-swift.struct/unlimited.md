# unlimited

**Framework**: RealityKit  
**Kind**: property  
**Role**: Type Property

No speed limit, cloth bodies can move at arbitrarily fast speeds.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
static var unlimited: ClothSimulationComponent.SpeedLimit { get }
```

## See Also

### Accessing speed limits
- [static var automatic: ClothSimulationComponent.SpeedLimit](./automatic.md)
  Automatically configured speed limit, which limits particle displacement per time step to reduce self-collision tunneling. The limit is proportionate to the particle density of the simulation; a higher density produces a more aggressive speed cap.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothsimulationcomponent/speedlimit-swift.struct/unlimited)*