# StatusDeviceOperatingSystemSupplementalBuildVersion

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Object

The status item that reports the device’s operating system supplemental build version and Background Security Improvement version.

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.1+
- watchOS 10.0+

## Declaration

```
object StatusDeviceOperatingSystemSupplementalBuildVersion
```

## Mentions

- [Deploying software updates using declarative management](./deploying-software-updates-using-declarative-management.md)

## Discussion

### Status item availability

|  |  |
| --- | --- |
| Allowed in supervised enrollment | iOS, macOS, Shared iPad, tvOS, visionOS, watchOS |
| Allowed in device enrollment | iOS, Shared iPad, tvOS, visionOS |
| Allowed in user enrollment | iOS, macOS, Shared iPad, visionOS |
| Allowed in local enrollment | iOS, macOS, Shared iPad, tvOS, visionOS, watchOS |
| Allowed in system scope | iOS, macOS, Shared iPad, tvOS, visionOS, watchOS |
| Allowed in user scope | macOS, Shared iPad |

### Status item example

```json
{
    "device": {
        "operating-system": {
            "supplemental": {
                "build-version": "24A346a"
            }
        }
    }
}
```

## Properties

- `device.operating-system.supplemental.build-version` (string) *(required)*: The operating system’s build and Background Security Improvement versions in use on the device, for example, `20A123a` or `20B27c`.

## See Also

### Device property items
- [object StatusDeviceBatteryHealth](./statusdevicebatteryhealth.md)
  The status item that reports the device’s battery health.
- [object StatusDeviceBatteryShipMode](./statusdevicebatteryshipmode.md)
  The status item that reports the device’s battery ship mode.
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

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/statusdeviceoperatingsystemsupplementalbuildversion)*