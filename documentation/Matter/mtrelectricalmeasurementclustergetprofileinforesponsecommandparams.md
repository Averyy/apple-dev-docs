# MTRElectricalMeasurementClusterGetProfileInfoResponseCommandParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Get Profile Info command in the Electrical Measurement cluster returns, which lists the profiled attributes and period.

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
class MTRElectricalMeasurementClusterGetProfileInfoResponseCommandParams
```

```objc
@interface MTRElectricalMeasurementClusterGetProfileInfoResponseCommandParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrelectricalmeasurementclustergetprofileinforesponsecommandparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var listOfAttributes: [Any]](./mtrelectricalmeasurementclustergetprofileinforesponsecommandparams/listofattributes.md)
- [var maxNumberOfIntervals: NSNumber](./mtrelectricalmeasurementclustergetprofileinforesponsecommandparams/maxnumberofintervals.md)
- [var profileCount: NSNumber](./mtrelectricalmeasurementclustergetprofileinforesponsecommandparams/profilecount.md)
- [var profileIntervalPeriod: NSNumber](./mtrelectricalmeasurementclustergetprofileinforesponsecommandparams/profileintervalperiod.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrelectricalmeasurementclustergetprofileinforesponsecommandparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrelectricalmeasurementclustergetprofileinforesponsecommandparams)*