# minEventNumber

**Framework**: Matter  
**Kind**: property  
**Role**: Instance Property

Sets a filter for which events will be reported in the read/subscribe interaction.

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
@NSCopying
var minEventNumber: NSNumber? { get set }
```

```objc
@property (nonatomic, copy, nullable) NSNumber * minEventNumber;
```

## Discussion

If nil (the default value), all of the queued events will be reported from lowest to highest event number.

If not nil, queued events with an event number smaller than minEventNumber will not be reported.


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrreadparams/mineventnumber)*