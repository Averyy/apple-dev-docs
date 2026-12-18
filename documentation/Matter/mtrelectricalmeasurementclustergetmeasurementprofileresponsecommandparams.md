# MTRElectricalMeasurementClusterGetMeasurementProfileResponseCommandParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Get Measurement Profile command in the Electrical Measurement cluster returns, which carries an attribute’s profile intervals.

**Availability**:
- iOS 16.1+ - Deprecated in 18.2
- iPadOS 16.1+ - Deprecated in 18.2
- Mac Catalyst 16.1+ - Deprecated in 18.2
- macOS 13.0+ - Deprecated in 15.2
- tvOS 16.1+ - Deprecated in 18.2
- visionOS 1.0+ - Deprecated in 2.2
- watchOS 9.1+ - Deprecated in 11.2

> **Deprecated**: This command has been removed

## Declaration

```swift
class MTRElectricalMeasurementClusterGetMeasurementProfileResponseCommandParams
```

```objc
@interface MTRElectricalMeasurementClusterGetMeasurementProfileResponseCommandParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrelectricalmeasurementclustergetmeasurementprofileresponsecommandparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var attributeId: NSNumber](./mtrelectricalmeasurementclustergetmeasurementprofileresponsecommandparams/attributeid.md)
- [var intervals: [Any]](./mtrelectricalmeasurementclustergetmeasurementprofileresponsecommandparams/intervals.md)
- [var numberOfIntervalsDelivered: NSNumber](./mtrelectricalmeasurementclustergetmeasurementprofileresponsecommandparams/numberofintervalsdelivered.md)
- [var profileIntervalPeriod: NSNumber](./mtrelectricalmeasurementclustergetmeasurementprofileresponsecommandparams/profileintervalperiod.md)
- [var startTime: NSNumber](./mtrelectricalmeasurementclustergetmeasurementprofileresponsecommandparams/starttime.md)
- [var status: NSNumber](./mtrelectricalmeasurementclustergetmeasurementprofileresponsecommandparams/status.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrelectricalmeasurementclustergetmeasurementprofileresponsecommandparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrelectricalmeasurementclustergetmeasurementprofileresponsecommandparams)*