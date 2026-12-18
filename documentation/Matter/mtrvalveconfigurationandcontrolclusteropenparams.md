# MTRValveConfigurationAndControlClusterOpenParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Open command in the Valve Configuration and Control cluster, which sets the valve to its open position.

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
class MTRValveConfigurationAndControlClusterOpenParams
```

```objc
@interface MTRValveConfigurationAndControlClusterOpenParams : NSObject
```

## Topics

### Instance Properties
- [var openDuration: NSNumber?](./mtrvalveconfigurationandcontrolclusteropenparams/openduration.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrvalveconfigurationandcontrolclusteropenparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var targetLevel: NSNumber?](./mtrvalveconfigurationandcontrolclusteropenparams/targetlevel.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrvalveconfigurationandcontrolclusteropenparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrvalveconfigurationandcontrolclusteropenparams)*