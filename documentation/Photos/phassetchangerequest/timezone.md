# timeZone

**Framework**: Photos  
**Kind**: property  
**Role**: Instance Property

The time zone in which the asset was captured.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+

## Declaration

```swift
var timeZone: TimeZone? { get set }
```

```objc
@property (nonatomic, copy, readwrite, nullable) NSTimeZone * timeZone;
```

## Discussion

The time zone applies to the asset’s [`creationDate`](../phasset/creationdate.md), including a creation date set in the same change request. Set to `nil` to restore the time zone Photos derives from the asset’s original metadata.


---

*[View on Apple Developer](https://developer.apple.com/documentation/photos/phassetchangerequest/timezone)*