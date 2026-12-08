# BatterySettings

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Object

The declaration to configure battery settings.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+

## Declaration

```
object BatterySettings
```

## Discussion

Specify `com.apple.configuration.battery.settings` as the declaration type.

The device doesn’t reach the target charge level immediately. After the `shippable` mode is applied, the device starts discharges the battery and reports the `preparing` state during the discharge. When the charge level has reached a level that meets shipping regulations, the device reports the `shippable` state.

Once the device is `shippable`, it locks ship mode for a period. Changing the value back to `normal` before that lock expires doesn’t resume normal charging right away: the device reports `reverting` until the lock expires, and then reports `normal`.

For more information about battery ship mode see [Prepare your iPhone 18 Pro Max to ship](https://support.apple.com/127848).

### Configuration availability

|  |  |
| --- | --- |
| Allowed in supervised enrollment | iOS |
| Allowed in device enrollment | N/A |
| Allowed in user enrollment | N/A |
| Allowed in local enrollment | N/A |
| Allowed in system scope | iOS |
| Allowed in user scope | N/A |
| Apply | Multiple configurations are combined and applied as a single effective configuration |

### Configuration example

This configuration makes the device prepare its battery for shipping.

```json
{
    "Type": "com.apple.configuration.battery.settings",
    "Identifier": "6E5F0B21-4B7C-4E64-9C1B-8F0D3A9E5C42",
    "ServerToken": "A1D9C7F3-2E58-4B0A-9D6E-5C3B7A1F8E04",
    "Payload": {
        "ShipMode": "shippable"
    }
}
```

## Properties

- `ShipMode` (string): The target ship mode for the device’s battery, which has the following values:

  - `normal`: The device charges its battery normally.
  - `shippable`: The device limits and discharges its battery so that it meets shipping regulations.

  The device reaches the target mode asynchronously and reports its progress with the `device.power.battery-ship-mode` status item.

  **Default**: `normal`; **Allowed Values**: `normal`, `shippable`

## See Also

### Configurations
- [object AccessibilitySettings](./accessibilitysettings.md)
  The declaration to configure accessibility settings.
- [object AccountCalDAV](./accountcaldav.md)
  The declaration to configure a Calendar account.
- [object AccountCardDAV](./accountcarddav.md)
  The declaration to configure a Contacts account.
- [object AccountExchange](./accountexchange.md)
  The declaration to configure an Exchange account.
- [object AccountGoogle](./accountgoogle.md)
  The declaration to configure a Google account.
- [object AccountLDAP](./accountldap.md)
  The declaration to configure a Lightweight Directory Access Protocol (LDAP) account.
- [object AccountMail](./accountmail.md)
  The declaration to configure a Mail account.
- [object AccountSettings](./accountsettings.md)
  The declaration to configure account settings.
- [object AccountSubscribedCalendar](./accountsubscribedcalendar.md)
  The declaration to configure a subscribed calendar.
- [object AppManaged](./appmanaged.md)
  The declaration to configure a managed app.
- [object AppSettings](./appsettings.md)
  The declaration to configure app settings.
- [object AudioAccessorySettings](./audioaccessorysettings.md)
  The declaration to configure audio accessory settings.
- [object ContentCaching](./contentcaching.md)
  The declaration to configure the Content Caching service.
- [object DiskManagementSettings](./diskmanagementsettings.md)
  The declaration to configure disk management settings on the device.
- [object ExtensibleSSO](./extensiblesso.md)
  The declaration to configure Extensible Single Sign-On.


---

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/batterysettings)*