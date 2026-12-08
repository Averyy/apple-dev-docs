# estimatedStartTime

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

The estimated device system start time.

**Availability**:
- iOS 16.5+
- iPadOS 16.5+
- Mac Catalyst 16.5+
- macOS 13.4+
- tvOS 16.5+
- visionOS 1.0+
- watchOS 9.5+

## Declaration

```swift
var estimatedStartTime: Date? { get }
```

```objc
@property (nonatomic, readonly, nullable) NSDate * estimatedStartTime;
```

## Discussion

A device can report its events with either calendar time or time since system start time. When events are reported with time since system start time, this property will return an estimation of the device system start time. Because a device may report timestamps this way due to the lack of a wall clock, system start time can only be estimated based on event receive time and the timestamp value, and this estimation may change over time.

Device reboots may also cause the estimated device start time to jump forward.

If events are always reported with calendar time, then this property will return nil.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdevice/estimatedstarttime)*