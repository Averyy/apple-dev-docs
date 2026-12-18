# MTRActionsClusterStartActionWithDurationParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Start Action With Duration command in the Actions cluster, which starts an action for a duration.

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
class MTRActionsClusterStartActionWithDurationParams
```

```objc
@interface MTRActionsClusterStartActionWithDurationParams : NSObject
```

## Topics

### Instance Properties
- [var actionID: NSNumber](./mtractionsclusterstartactionwithdurationparams/actionid.md)
- [var duration: NSNumber](./mtractionsclusterstartactionwithdurationparams/duration.md)
- [var invokeID: NSNumber?](./mtractionsclusterstartactionwithdurationparams/invokeid.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtractionsclusterstartactionwithdurationparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtractionsclusterstartactionwithdurationparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtractionsclusterstartactionwithdurationparams)*