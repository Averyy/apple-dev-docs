# WebContentFilterPlugin

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Object

The declaration to configure a WebContent Filter that uses a plugin.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```
object WebContentFilterPlugin
```

## Discussion

Specify `com.apple.configuration.webcontent-filter.plugin` as the declaration type.

### Configuration availability

|  |  |
| --- | --- |
| Allowed in supervised enrollment | iOS, macOS, Shared iPad, visionOS |
| Allowed in device enrollment | iOS, Shared iPad, visionOS |
| Allowed in user enrollment | iOS, Shared iPad, visionOS |
| Allowed in local enrollment | iOS, macOS, Shared iPad, visionOS |
| Allowed in system scope | iOS, macOS, Shared iPad, visionOS |
| Allowed in user scope | N/A |
| Apply | Multiple configurations are applied separately |

### Configuration examples

**Plugin bundle**:

This configuration sets up a web content filter using a Network Extension plugin bundle.

```json
{
    "Type": "com.apple.configuration.webcontent-filter.plugin",
    "Identifier": "EB13EE2B-5D63-4EBA-810F-5B81D07F5017",
    "ServerToken": "E180CA9A-F089-4FA3-BBDF-94CC159C4AE8",
    "Payload": {
        "VisibleName": "Content Filter",
        "PluginBundleID": "com.example.contentfilter",
        "ServerAddress": "filter.example.com",
        "ContentFilterUUID": "A1B2C3D4-E5F6-7890-ABCD-EF1234567890"
    }
}
```

**Socket filter in macOS**:

This configuration enables socket filtering, identifying the data provider by its bundle ID and designated requirement.

```json
{
    "Type": "com.apple.configuration.webcontent-filter.plugin",
    "Identifier": "7C1D2E3F-4A5B-4C6D-8E9F-0A1B2C3D4E5F",
    "ServerToken": "9B8A7C6D-5E4F-4A3B-9C2D-1E0F9A8B7C6D",
    "Payload": {
        "VisibleName": "Content Filter (System Extension)",
        "PluginBundleID": "com.example.contentfilter",
        "ContentFilterUUID": "A1B2C3D4-E5F6-7890-ABCD-EF1234567890",
        "Filter": {
            "Sockets": {
                "Enabled": true,
                "ProviderComposedIdentifier": "com.example.contentfilter.dataprovider {identifier \"com.example.contentfilter.dataprovider\" and anchor apple generic and certificate leaf[subject.OU] = \"ABCDE12345\"}"
            }
        }
    }
}
```

## Topics

### Objects
- [object WebContentFilterPluginAuthenticationObject](./webcontentfilterpluginauthenticationobject.md)
  Settings that control authentication.
- [object WebContentFilterPluginFilterObject](./webcontentfilterpluginfilterobject.md)
  Settings that control authentication.
- [object WebContentFilterPluginVendorConfigObject](./webcontentfilterpluginvendorconfigobject.md)
  The custom dictionary that the filtering service plug-in needs.

## Properties

- `Authentication` (WebContentFilterPluginAuthenticationObject): Settings that control authentication.
- `ContentFilterUUID` (string): A globally unique identifier for this content filter configuration. The content filter processes network traffic for managed apps with the same `ContentFilterUUID` in their app attributes. This key must be present for unsupervised devices and user enrollment.

  Available: iOS 27+ | iPadOS 27+ | visionOS 27+
- `Filter` (WebContentFilterPluginFilterObject): Settings that control authentication.
- `Organization` (string): The organization string to pass to the third-party plug-in.
- `PluginBundleID` (string) *(required)*: The bundle ID of the plug-in that provides filtering service. Consult your filtering solution vendor to determine what to specify for this value.
- `ServerAddress` (string): The server address, which may be the IP address, hostname, or URL.
- `VendorConfig` (WebContentFilterPluginVendorConfigObject): The custom dictionary that the filtering service plug-in needs.
- `VisibleName` (string) *(required)*: The name of the web content filter that the system displays on the device.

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

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/webcontentfilterplugin)*