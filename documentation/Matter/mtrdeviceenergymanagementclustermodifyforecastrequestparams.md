# MTRDeviceEnergyManagementClusterModifyForecastRequestParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Modify Forecast Request command in the Device Energy Management cluster, which adjusts the slots of a forecast.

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
class MTRDeviceEnergyManagementClusterModifyForecastRequestParams
```

```objc
@interface MTRDeviceEnergyManagementClusterModifyForecastRequestParams : NSObject
```

## Topics

### Instance Properties
- [var cause: NSNumber](./mtrdeviceenergymanagementclustermodifyforecastrequestparams/cause.md)
- [var forecastID: NSNumber](./mtrdeviceenergymanagementclustermodifyforecastrequestparams/forecastid.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrdeviceenergymanagementclustermodifyforecastrequestparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var slotAdjustments: [Any]](./mtrdeviceenergymanagementclustermodifyforecastrequestparams/slotadjustments.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdeviceenergymanagementclustermodifyforecastrequestparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdeviceenergymanagementclustermodifyforecastrequestparams)*