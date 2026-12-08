# URLSessionTaskMetrics.EarlyDataStatus.attempted

**Framework**: Foundation  
**Kind**: case  
**Role**: Case

The request was sent in early data, but the server didn’t accept it.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
case attempted
```

```c
NSURLSessionTaskMetricsEarlyDataStatusAttempted
```

## Discussion

Either the server rejected early data, or the handshake never completed.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/urlsessiontaskmetrics/earlydatastatus/attempted)*