# MTRCommissionerControlClusterCommissionNodeParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Commission Node command in the Commissioner Control cluster, which asks the server to commission an approved request.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+
- macOS 15.4+
- tvOS 18.4+
- visionOS 2.4+
- watchOS 11.4+

## Declaration

```swift
class MTRCommissionerControlClusterCommissionNodeParams
```

```objc
@interface MTRCommissionerControlClusterCommissionNodeParams : NSObject
```

## Topics

### Instance Properties
- [var requestID: NSNumber](./mtrcommissionercontrolclustercommissionnodeparams/requestid.md)
- [var responseTimeoutSeconds: NSNumber](./mtrcommissionercontrolclustercommissionnodeparams/responsetimeoutseconds.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcommissionercontrolclustercommissionnodeparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcommissionercontrolclustercommissionnodeparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcommissionercontrolclustercommissionnodeparams)*