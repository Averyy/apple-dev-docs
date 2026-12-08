# shouldReportEventsUrgently

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Controls whether events will be reported urgently. The default value is YES.

**Availability**:
- iOS 16.4+
- iPadOS 16.4+
- Mac Catalyst 16.4+
- macOS 13.3+
- tvOS 16.4+
- visionOS 1.0+
- watchOS 9.4+

## Declaration

```swift
var shouldReportEventsUrgently: Bool { get set }
```

```objc
@property (nonatomic, assign, getter=shouldReportEventsUrgently) BOOL reportEventsUrgently;
```

## Discussion

If YES, the events will be reported as soon as the minInterval does not prevent it.

If NO, the events will be reported at the maximum interval.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrsubscribeparams/shouldreporteventsurgently)*