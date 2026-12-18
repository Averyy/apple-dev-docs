# MTRCommissionerControlClusterRequestCommissioningApprovalParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Request Commissioning Approval command in the Commissioner Control cluster, which requests approval to commission a node.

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
class MTRCommissionerControlClusterRequestCommissioningApprovalParams
```

```objc
@interface MTRCommissionerControlClusterRequestCommissioningApprovalParams : NSObject
```

## Topics

### Instance Properties
- [var label: String?](./mtrcommissionercontrolclusterrequestcommissioningapprovalparams/label.md)
- [var productID: NSNumber](./mtrcommissionercontrolclusterrequestcommissioningapprovalparams/productid.md)
- [var requestID: NSNumber](./mtrcommissionercontrolclusterrequestcommissioningapprovalparams/requestid.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrcommissionercontrolclusterrequestcommissioningapprovalparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrcommissionercontrolclusterrequestcommissioningapprovalparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var vendorID: NSNumber](./mtrcommissionercontrolclusterrequestcommissioningapprovalparams/vendorid.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcommissionercontrolclusterrequestcommissioningapprovalparams)*