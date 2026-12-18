# MTRDiagnosticLogsClusterRetrieveLogsRequestParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Retrieve Logs Request command in the Diagnostic Logs cluster, which requests diagnostic logs from a node.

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
class MTRDiagnosticLogsClusterRetrieveLogsRequestParams
```

```objc
@interface MTRDiagnosticLogsClusterRetrieveLogsRequestParams : NSObject
```

## Topics

### Instance Properties
- [var intent: NSNumber](./mtrdiagnosticlogsclusterretrievelogsrequestparams/intent.md)
- [var requestedProtocol: NSNumber](./mtrdiagnosticlogsclusterretrievelogsrequestparams/requestedprotocol.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrdiagnosticlogsclusterretrievelogsrequestparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdiagnosticlogsclusterretrievelogsrequestparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var transferFileDesignator: String?](./mtrdiagnosticlogsclusterretrievelogsrequestparams/transferfiledesignator.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdiagnosticlogsclusterretrievelogsrequestparams)*