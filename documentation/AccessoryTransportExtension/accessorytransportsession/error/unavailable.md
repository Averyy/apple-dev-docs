# AccessoryTransportSession.Error.unavailable

**Framework**: Accessory Transport Extension  
**Kind**: case  
**Role**: Case

An error that indicates the system can’t run the feature on the device.

**Availability**:
- iOS 27.3+

## Declaration

```swift
case unavailable
```

## Discussion

[`activate()`](../../accessoryfeatureruntimesession/activate%28%29.md), [`requestAuthorization(for:)`](../../accessoryworker/requestauthorization%28for%29.md), and [`requestAuthorization(for:)`](../../accessorygpuworker/requestauthorization%28for%29.md) throw this error when the system determines that the feature isn’t currently eligible to run on the device. [`makeFeatureSession(_:)`](../makefeaturesession%28_%29.md) doesn’t throw it. If a device loses eligibility while a feature session is already running, the system passes the error to [`sessionInvalidated(error:)`](../../accessoryfeatureruntimesessionhandler/sessioninvalidated%28error%29.md) instead. The system also passes this error to that method when it rejects an [`AccessoryGPUWorker`](../../accessorygpuworker.md) task during activation, and when a GPU worker task reaches its three-minute limit.

The system uses only the device’s region to determine eligibility for the errors that [`activate()`](../../accessoryfeatureruntimesession/activate%28%29.md) and [`requestAuthorization(for:)`](../../accessoryworker/requestauthorization%28for%29.md) throw. The system restricts [`AccessoryWorker`](../../accessoryworker.md) and [`AccessoryGPUWorker`](../../accessorygpuworker.md) to the EU-region devices described in [Accessory Transport Extension](../../AccessoryTransportExtension.md), and it doesn’t restrict eligibility by device class.

## See Also

### Identifying session errors
- [AccessoryTransportSession.Error.invalidated](./invalidated.md)
  An error that indicates the session is invalidated.
- [AccessoryTransportSession.Error.unsupported](./unsupported.md)
  An error that indicates a client-provided value or operation isn’t supported.
- [AccessoryTransportSession.Error.unknown](./unknown.md)
  An error that indicates a failure with an unknown cause.


---

*[View on Apple Developer](https://developer.apple.com/documentation/accessorytransportextension/accessorytransportsession/error/unavailable)*