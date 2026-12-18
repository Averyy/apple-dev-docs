# MTRThermostatClusterSetpointRaiseLowerParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Setpoint Raise Lower command in the Thermostat cluster, which adjusts the heating setpoint, cooling setpoint, or both.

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
class MTRThermostatClusterSetpointRaiseLowerParams
```

```objc
@interface MTRThermostatClusterSetpointRaiseLowerParams : NSObject
```

## Overview

Pass an instance of this type to the [`setpointRaiseLower(with:completion:)`](./mtrbaseclusterthermostat/setpointraiselower%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var amount: NSNumber](./mtrthermostatclustersetpointraiselowerparams/amount.md)
- [var mode: NSNumber](./mtrthermostatclustersetpointraiselowerparams/mode.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrthermostatclustersetpointraiselowerparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrthermostatclustersetpointraiselowerparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrthermostatclustersetpointraiselowerparams)*