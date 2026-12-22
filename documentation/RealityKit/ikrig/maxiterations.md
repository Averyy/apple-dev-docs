# maxIterations

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The maximum number of iterations the solver is allowed to do per frame.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
var maxIterations: Int
```

## Discussion

If the pose satisfies all of the demands using less iterations, the solve stops early.

> **Note**: Values of `0` or less, result in the constant output of the last solved pose.

## See Also

### Tuning the solver
- [var globalFkWeight: Float](./globalfkweight.md)
  The solver global weight for the forward kinematics demands.
- [var globalLimitsWeight: Float](./globallimitsweight.md)
  The solver global weight for the joint rotation limits.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/ikrig/maxiterations)*