# StatusDeviceBatteryShipMode

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Object

The status item that reports the device’s battery ship mode.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+

## Declaration

```
object StatusDeviceBatteryShipMode
```

## Discussion

The device reports `preparing` and `reverting` while it moves towards the target mode set by the `ShipMode` key of the `com.apple.configuration.battery.settings` configuration. Both transitions take time to complete: `preparing` lasts until the battery discharges to a compliant charge level, and `reverting` lasts until the ship mode lock expires.

A device that reports `error` doesn’t meet shipping regulations and can’t reach a compliant charge level.

A device that reports `not-applicable` doesn’t need ship mode: its battery capacity is already within shipping regulations, so it can ship without any preparation.

### Status item availability

|  |  |
| --- | --- |
| Allowed in supervised enrollment | iOS |
| Allowed in device enrollment | N/A |
| Allowed in user enrollment | N/A |
| Allowed in local enrollment | N/A |
| Allowed in system scope | iOS |
| Allowed in user scope | N/A |

### Status item example

```json
{
    "device": {
        "power": {
            "battery-ship-mode": "preparing"
        }
    }
}
```

## Properties

- `device.power.battery-ship-mode` (string) *(required)*: The battery ship mode status, which has the following values:

  - `normal`: The device charges its battery normally.
  - `preparing`: The device is limiting and discharging the battery to reach a charge level that meets shipping regulations.
  - `shippable`: The battery is at a charge level that meets shipping regulations.
  - `reverting`: The device is waiting for the ship mode lock to expire before it resumes normal charging.
  - `error`: The device can’t bring the battery to a charge level that meets shipping regulations.
  - `not-applicable`: Battery ship mode doesn’t apply to the device.

  The `preparing` and `reverting` states are transient.

  **Allowed Values**: `normal`, `preparing`, `shippable`, `reverting`, `error`, `not-applicable`

## See Also

### Device property items
- [object StatusDeviceBatteryHealth](./statusdevicebatteryhealth.md)
  The status item that reports the device’s battery health.
- [object StatusDeviceModelFamily](./statusdevicemodelfamily.md)
  The status item that reports the device’s hardware model family.
- [object StatusDeviceModelIdentifier](./statusdevicemodelidentifier.md)
  The status item that reports the device’s hardware model identifier.
- [object StatusDeviceModelMarketingName](./statusdevicemodelmarketingname.md)
  The status item that reports the device’s model marketing name.
- [object StatusDeviceModelNumber](./statusdevicemodelnumber.md)
  The status item that reports the device’s hardware number.
- [object StatusDeviceOperatingSystemBuildVersion](./statusdeviceoperatingsystembuildversion.md)
  The status item that reports the device’s operating system build version.
- [object StatusDeviceOperatingSystemFamily](./statusdeviceoperatingsystemfamily.md)
  The status item that reports the device’s operating system family.
- [object StatusDeviceOperatingSystemMarketingName](./statusdeviceoperatingsystemmarketingname.md)
  The status item that reports the device’s operating system marketing name.
- [object StatusDeviceOperatingSystemSupplementalBuildVersion](./statusdeviceoperatingsystemsupplementalbuildversion.md)
  The status item that reports the device’s operating system supplemental build version and Background Security Improvement version.
- [object StatusDeviceOperatingSystemSupplementalExtraVersion](./statusdeviceoperatingsystemsupplementalextraversion.md)
  The status item that reports the device’s operating system Background Security Improvement version.
- [object StatusDeviceOperatingSystemVersion](./statusdeviceoperatingsystemversion.md)
  The status item that reports the device’s operating system version.
- [object StatusDeviceSerialNumber](./statusdeviceserialnumber.md)
  The status item that reports the device’s serial number.
- [object StatusDeviceSystemHealth](./statusdevicesystemhealth.md)
  The status item that reports the device’s system health.
- [object StatusDeviceUDID](./statusdeviceudid.md)
  The status item that reports the device’s UDID.


---

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/statusdevicebatteryshipmode)*