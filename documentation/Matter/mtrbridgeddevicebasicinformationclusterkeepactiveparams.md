# MTRBridgedDeviceBasicInformationClusterKeepActiveParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Keep Active command in the Bridged Device Basic Information cluster, which keeps a bridged device active for a duration.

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
class MTRBridgedDeviceBasicInformationClusterKeepActiveParams
```

```objc
@interface MTRBridgedDeviceBasicInformationClusterKeepActiveParams : NSObject
```

## Topics

### Instance Properties
- [var serverSideProcessingTimeout: NSNumber?](./mtrbridgeddevicebasicinformationclusterkeepactiveparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var stayActiveDuration: NSNumber](./mtrbridgeddevicebasicinformationclusterkeepactiveparams/stayactiveduration.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrbridgeddevicebasicinformationclusterkeepactiveparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var timeoutMs: NSNumber](./mtrbridgeddevicebasicinformationclusterkeepactiveparams/timeoutms.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbridgeddevicebasicinformationclusterkeepactiveparams)*