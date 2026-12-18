# MTRAdministratorCommissioningClusterOpenCommissioningWindowParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Open Commissioning Window command in the Administrator Commissioning cluster, which puts a node into commissioning mode.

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
class MTRAdministratorCommissioningClusterOpenCommissioningWindowParams
```

```objc
@interface MTRAdministratorCommissioningClusterOpenCommissioningWindowParams : NSObject
```

## Topics

### Instance Properties
- [var commissioningTimeout: NSNumber](./mtradministratorcommissioningclusteropencommissioningwindowparams/commissioningtimeout.md)
- [var discriminator: NSNumber](./mtradministratorcommissioningclusteropencommissioningwindowparams/discriminator.md)
- [var iterations: NSNumber](./mtradministratorcommissioningclusteropencommissioningwindowparams/iterations.md)
- [var pakePasscodeVerifier: Data](./mtradministratorcommissioningclusteropencommissioningwindowparams/pakepasscodeverifier.md)
- [var pakeVerifier: Data](./mtradministratorcommissioningclusteropencommissioningwindowparams/pakeverifier.md)
- [var salt: Data](./mtradministratorcommissioningclusteropencommissioningwindowparams/salt.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtradministratorcommissioningclusteropencommissioningwindowparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtradministratorcommissioningclusteropencommissioningwindowparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtradministratorcommissioningclusteropencommissioningwindowparams)*