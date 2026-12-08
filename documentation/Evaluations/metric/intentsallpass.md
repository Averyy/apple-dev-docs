# intentsAllPass

**Framework**: Evaluations  
**Kind**: property  
**Role**: Type Property

A metric that passes when every intent expectation in the scenario holds.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+
- Xcode 27.0+

## Declaration

```swift
static let intentsAllPass: Metric
```

## Discussion

This covers `Calls` of every ordering: ordered, unordered and disallowed. The report’s table shows each one that did not hold.


---

*[View on Apple Developer](https://developer.apple.com/documentation/evaluations/metric/intentsallpass)*