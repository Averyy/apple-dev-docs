# updateCount

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The total number of updates in the simulation including the update that immediately precedes this event.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
let updateCount: UInt64
```

## See Also

### Accessing update information
- [let simulationEntity: Entity](./simulationentity.md)
  The entity that has the simulation component that this event originates from.
- [let deltaTime: TimeInterval](./deltatime.md)
  The duration of the simulation update, in seconds, that this event represents.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothsimulationevents/afterupdate/updatecount)*