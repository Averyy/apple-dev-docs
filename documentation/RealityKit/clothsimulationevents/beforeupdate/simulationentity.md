# simulationEntity

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The entity that has the simulation component that this event originates from.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
let simulationEntity: Entity
```

## See Also

### Inspecting the update
- [let updateCount: UInt64](./updatecount.md)
  The total number of updates in the simulation including the next update that immediately follows this event.
- [let deltaTime: TimeInterval](./deltatime.md)
  The duration of the simulation update, in seconds, that this event represents.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothsimulationevents/beforeupdate/simulationentity)*