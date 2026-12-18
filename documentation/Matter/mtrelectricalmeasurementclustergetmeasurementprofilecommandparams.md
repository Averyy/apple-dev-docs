# MTRElectricalMeasurementClusterGetMeasurementProfileCommandParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Get Measurement Profile command in the Electrical Measurement cluster, which retrieves a measurement profile for an attribute.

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
class MTRElectricalMeasurementClusterGetMeasurementProfileCommandParams
```

```objc
@interface MTRElectricalMeasurementClusterGetMeasurementProfileCommandParams : NSObject
```

## Topics

### Instance Properties
- [var attributeId: NSNumber](./mtrelectricalmeasurementclustergetmeasurementprofilecommandparams/attributeid.md)
- [var numberOfIntervals: NSNumber](./mtrelectricalmeasurementclustergetmeasurementprofilecommandparams/numberofintervals.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrelectricalmeasurementclustergetmeasurementprofilecommandparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var startTime: NSNumber](./mtrelectricalmeasurementclustergetmeasurementprofilecommandparams/starttime.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrelectricalmeasurementclustergetmeasurementprofilecommandparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrelectricalmeasurementclustergetmeasurementprofilecommandparams)*