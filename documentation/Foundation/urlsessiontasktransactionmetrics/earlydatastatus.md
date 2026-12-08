# earlyDataStatus

**Framework**: Foundation  
**Kind**: property  
**Role**: Instance Property

Whether the request was sent in TLS early data, and whether the server accepted it.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 13.1+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
var earlyDataStatus: URLSessionTaskMetrics.EarlyDataStatus { get }
```

```objc
@property (readonly) NSURLSessionTaskMetricsEarlyDataStatus earlyDataStatus;
```

## Discussion

Early data isn’t supported in the classic loading mode, where this value is always `NSURLSessionTaskMetricsEarlyDataStatusNotAttempted`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/urlsessiontasktransactionmetrics/earlydatastatus)*