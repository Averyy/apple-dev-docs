# activityType

**Framework**: HealthKit  
**Kind**: property  
**Role**: Instance Property

The workout activity performed during this session.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 17.0+
- macOS
- visionOS 1.0+
- watchOS 2.0+ - Deprecated in 3.0

## Declaration

```swift
var activityType: HKWorkoutActivityType { get }
```

```objc
@property (readonly) HKWorkoutActivityType activityType;
```

## Discussion

> **Note**: In watchOS 3 and later, use [`workoutConfiguration`](./workoutconfiguration.md) instead.

For a list of possible activity types, see [`HKWorkoutActivityType`](../hkworkoutactivitytype.md).

## See Also

### Accessing session data
- [var workoutConfiguration: HKWorkoutConfiguration](./workoutconfiguration.md)
  The configuration object that describes this workout.
- [var endDate: Date?](./enddate.md)
  The ending time and date for this workout session.
- [var startDate: Date?](./startdate.md)
  The starting time and date for this workout session.
- [var state: HKWorkoutSessionState](./state.md)
  The workout session’s current state.
- [var type: HKWorkoutSessionType](./type.md)
  A value that indicates whether the session is a primary session or a mirrored session.
- [var locationType: HKWorkoutSessionLocationType](./locationtype.md)
  A value that indicates whether the workout session occurred indoors or outdoors.


---

*[View on Apple Developer](https://developer.apple.com/documentation/healthkit/hkworkoutsession/activitytype)*