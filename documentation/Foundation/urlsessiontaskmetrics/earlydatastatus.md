# URLSessionTaskMetrics.EarlyDataStatus

**Framework**: Foundation  
**Kind**: enum  
**Role**: Enumeration

Whether a request was sent in TLS early data, and whether the server accepted it.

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
enum EarlyDataStatus
```

```c
enum NSURLSessionTaskMetricsEarlyDataStatus : NSInteger;
```

## Topics

### Enumeration Cases
- [URLSessionTaskMetrics.EarlyDataStatus.attempted](./earlydatastatus/attempted.md)
  The request was sent in early data, but the server didn’t accept it.
- [URLSessionTaskMetrics.EarlyDataStatus.attemptedAndAccepted](./earlydatastatus/attemptedandaccepted.md)
  The request was sent in early data, and the server accepted it.
- [URLSessionTaskMetrics.EarlyDataStatus.notAttempted](./earlydatastatus/notattempted.md)
  The request wasn’t sent in early data.
### Initializers
- [init?(rawValue: Int)](./earlydatastatus/init%28rawvalue%29.md)

## Relationships

### Conforms To
- [BitwiseCopyable](../../Swift/bitwisecopyable.md)
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
- [RawRepresentable](../../Swift/rawrepresentable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/urlsessiontaskmetrics/earlydatastatus)*