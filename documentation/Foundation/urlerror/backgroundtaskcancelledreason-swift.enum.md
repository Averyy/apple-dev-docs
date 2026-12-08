# URLError.BackgroundTaskCancelledReason

**Framework**: Foundation  
**Kind**: enum  
**Role**: Enumeration

An enumeration of reasons used to explain the cancellation of a background task.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 13.0+
- visionOS 1.0+
- watchOS 6.0+

## Declaration

```swift
enum BackgroundTaskCancelledReason
```

## Topics

### Cancellation reasons
- [URLError.BackgroundTaskCancelledReason.backgroundUpdatesDisabled](./backgroundtaskcancelledreason-swift.enum/backgroundupdatesdisabled.md)
  A reason that indicates the system canceled the background task because background tasks are disabled.
- [URLError.BackgroundTaskCancelledReason.insufficientSystemResources](./backgroundtaskcancelledreason-swift.enum/insufficientsystemresources.md)
  A reason that indicates the system canceled the background task because it lacks sufficient resources to perform the task.
- [URLError.BackgroundTaskCancelledReason.userForceQuitApplication](./backgroundtaskcancelledreason-swift.enum/userforcequitapplication.md)
  A reason that indicates the system canceled the background task because the user force-quit the application.

## Relationships

### Conforms To
- [Copyable](../../Swift/copyable.md)
- [Equatable](../../Swift/equatable.md)
- [Escapable](../../Swift/escapable.md)
- [Hashable](../../Swift/hashable.md)
- [RawRepresentable](../../Swift/rawrepresentable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Error details
- [var errorCode: Int](./errorcode.md)
- [var errorUserInfo: [String : Any]](./erroruserinfo.md)
- [var failingURL: URL?](./failingurl.md)
  The URL which caused a load to fail.
- [var failureURLPeerTrust: SecTrust?](./failureurlpeertrust.md)
  The state of a failed SSL handshake.
- [var failureURLString: String?](./failureurlstring.md)
  The string for the URL which caused a load to fail.
- [var downloadTaskResumeData: Data?](./downloadtaskresumedata.md)
  An opaque data object used to resume a failed download task.
- [var backgroundTaskCancelledReason: URLError.BackgroundTaskCancelledReason?](./backgroundtaskcancelledreason-swift.property.md)
  The reason for canceling a background task.
- [var networkUnavailableReason: URLError.NetworkUnavailableReason?](./networkunavailablereason-swift.property.md)
  The reason the network was unavailable for a task.
- [URLError.NetworkUnavailableReason](./networkunavailablereason-swift.enum.md)
  An enumeration of reasons explaining why a task couldn’t satisfy networking constraints.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/urlerror/backgroundtaskcancelledreason-swift.enum)*