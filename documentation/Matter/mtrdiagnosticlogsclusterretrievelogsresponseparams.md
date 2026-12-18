# MTRDiagnosticLogsClusterRetrieveLogsResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Retrieve Logs Request command in the Diagnostic Logs cluster returns, which carries a status and log content.

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
class MTRDiagnosticLogsClusterRetrieveLogsResponseParams
```

```objc
@interface MTRDiagnosticLogsClusterRetrieveLogsResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrdiagnosticlogsclusterretrievelogsresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var content: Data](./mtrdiagnosticlogsclusterretrievelogsresponseparams/content.md)
- [var logContent: Data](./mtrdiagnosticlogsclusterretrievelogsresponseparams/logcontent.md)
- [var status: NSNumber](./mtrdiagnosticlogsclusterretrievelogsresponseparams/status.md)
- [var timeSinceBoot: NSNumber?](./mtrdiagnosticlogsclusterretrievelogsresponseparams/timesinceboot.md)
- [var timeStamp: NSNumber?](./mtrdiagnosticlogsclusterretrievelogsresponseparams/timestamp.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdiagnosticlogsclusterretrievelogsresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var utcTimeStamp: NSNumber?](./mtrdiagnosticlogsclusterretrievelogsresponseparams/utctimestamp.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdiagnosticlogsclusterretrievelogsresponseparams)*