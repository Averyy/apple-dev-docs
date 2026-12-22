# SiriSettings

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Object

The declaration to configure Siri settings.

**Availability**:
- iOS 26.4+
- iPadOS 26.4+
- Mac Catalyst 26.4+
- macOS 26.4+
- tvOS 27.0+
- visionOS 26.4+
- watchOS 26.4+

## Declaration

```
object SiriSettings
```

## Discussion

Specify `com.apple.configuration.siri.settings` as the declaration type.

### Configuration availability

|  |  |
| --- | --- |
| Allowed in supervised enrollment | iOS, macOS, Shared iPad, tvOS, visionOS, watchOS |
| Allowed in device enrollment | N/A |
| Allowed in user enrollment | N/A |
| Allowed in local enrollment | N/A |
| Allowed in system scope | iOS, macOS, Shared iPad, tvOS, visionOS, watchOS |
| Allowed in user scope | macOS, Shared iPad |
| Apply | Multiple configurations are combined and applied as a single effective configuration |

### Configuration examples

This configuration restricts Siri features.

```json
{
    "Type": "com.apple.configuration.siri.settings",
    "Identifier": "A1B2C3D4-E5F6-4A5B-9C8D-7E6F5A4B3C2D",
    "ServerToken": "F1E2D3C4-B5A6-4D5E-8F9A-0B1C2D3E4F5A",
    "Payload": {
        "Enabled": false,
        "AllowSiriAI": false,
        "AllowUserGeneratedContent": false,
        "AllowWhileLocked": false,
        "ForceProfanityFilter": true,
        "ForceReduceSensitiveContent": true
    }
}
```

## Properties

- `AllowAutomaticNotes` (boolean): If `false`, disables Siri Automatic Notes on any Apple Watch paired with an iPhone.

  > **Note**:  The feature this restriction controls is only available in beta releases. The feature isn’t available in the public 27.3 release.

  Available: iOS 27.3+ | iPadOS 27.3+

  **Default**: `true`
- `AllowLiveRewind` (boolean): If `false`, disables Siri Live Rewind on any Apple Watch paired with an iPhone.

  > **Note**:  The feature this restriction controls is only available in beta releases. The feature isn’t available in the public 27.3 release.

  Available: iOS 27.3+ | iPadOS 27.3+

  **Default**: `true`
- `AllowSiriAI` (boolean): If `false`, disables the Siri AI specific features of Siri.

  Available: iOS 27+ | iPadOS 27+ | macOS 27+ | visionOS 27+

  **Default**: `true`
- `AllowUserGeneratedContent` (boolean): If `false`, disables Siri user-generated content.

  Available: iOS 26.4+ | iPadOS 26.4+ | watchOS 26.4+

  **Default**: `true`
- `AllowWhileLocked` (boolean): If `false`, disables Siri while locked.

  Available: iOS 26.4+ | iPadOS 26.4+ | watchOS 26.4+

  **Default**: `true`
- `Enabled` (boolean): If `false`, disables Siri.

  Available: iOS 26.4+ | iPadOS 26.4+ | macOS 26.4+ | tvOS 27+ | visionOS 26.4+

  **Default**: `true`
- `ForceProfanityFilter` (boolean): If `true`, forces Siri profanity filter.

  Available: iOS 26.4+ | iPadOS 26.4+ | macOS 26.4+

  **Default**: `false`
- `ForceReduceSensitiveContent` (boolean): If `true`, forces Siri to reduce sensitive content.

  Available: iOS 27+ | iPadOS 27+ | macOS 27+ | visionOS 27+

  **Default**: `false`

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
- [object BatterySettings](./batterysettings.md)
  The declaration to configure battery settings.
- [object ContentCaching](./contentcaching.md)
  The declaration to configure the Content Caching service.
- [object DiskManagementSettings](./diskmanagementsettings.md)
  The declaration to configure disk management settings on the device.


---

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/sirisettings)*