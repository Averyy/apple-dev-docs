# MTRAccountLoginClusterLoginParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Login command in the Account Login cluster, which lets a content app assume a commissionee’s user account.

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
class MTRAccountLoginClusterLoginParams
```

```objc
@interface MTRAccountLoginClusterLoginParams : NSObject
```

## Topics

### Instance Properties
- [var serverSideProcessingTimeout: NSNumber?](./mtraccountloginclusterloginparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var setupPIN: String](./mtraccountloginclusterloginparams/setuppin.md)
- [var tempAccountIdentifier: String](./mtraccountloginclusterloginparams/tempaccountidentifier.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtraccountloginclusterloginparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var node: NSNumber?](./mtraccountloginclusterloginparams/node.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtraccountloginclusterloginparams)*