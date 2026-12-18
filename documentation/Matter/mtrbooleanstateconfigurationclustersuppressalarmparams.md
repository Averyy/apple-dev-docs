# MTRBooleanStateConfigurationClusterSuppressAlarmParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Suppress Alarm command in the Boolean State Configuration cluster, which suppresses the specified alarm modes.

**Availability**:
- iOS 17.6+
- iPadOS 17.6+
- Mac Catalyst 17.6+
- macOS 14.6+
- tvOS 17.6+
- visionOS 1.0+
- watchOS 10.6+

## Declaration

```swift
class MTRBooleanStateConfigurationClusterSuppressAlarmParams
```

```objc
@interface MTRBooleanStateConfigurationClusterSuppressAlarmParams : NSObject
```

## Topics

### Instance Properties
- [var alarmsToSuppress: NSNumber](./mtrbooleanstateconfigurationclustersuppressalarmparams/alarmstosuppress.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrbooleanstateconfigurationclustersuppressalarmparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrbooleanstateconfigurationclustersuppressalarmparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrbooleanstateconfigurationclustersuppressalarmparams)*