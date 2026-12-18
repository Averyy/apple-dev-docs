# MTRThermostatClusterAtomicRequestParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Atomic Request command in the Thermostat cluster, which begins, commits, or cancels an atomic write.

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
class MTRThermostatClusterAtomicRequestParams
```

```objc
@interface MTRThermostatClusterAtomicRequestParams : NSObject
```

## Overview

Pass an instance of this type to the [`atomicRequest(with:completion:)`](./mtrbaseclusterthermostat/atomicrequest%28with,completion%29.md) method.

## Topics

### Instance Properties
- [var attributeRequests: [Any]](./mtrthermostatclusteratomicrequestparams/attributerequests.md)
- [var requestType: NSNumber](./mtrthermostatclusteratomicrequestparams/requesttype.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrthermostatclusteratomicrequestparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrthermostatclusteratomicrequestparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var timeout: NSNumber?](./mtrthermostatclusteratomicrequestparams/timeout.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrthermostatclusteratomicrequestparams)*