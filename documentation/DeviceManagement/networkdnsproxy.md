# NetworkDNSProxy

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Object

The declaration to configure DNS proxy settings.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```
object NetworkDNSProxy
```

## Discussion

Specify `com.apple.configuration.network.dns-proxy` as the declaration type.

### Configuration availability

|  |  |
| --- | --- |
| Allowed in supervised enrollment | iOS, macOS, Shared iPad, visionOS |
| Allowed in device enrollment | iOS, Shared iPad, visionOS |
| Allowed in user enrollment | iOS, Shared iPad, visionOS |
| Allowed in local enrollment | macOS |
| Allowed in system scope | iOS, macOS, Shared iPad, visionOS |
| Allowed in user scope | N/A |
| Apply | Only a single configuration is applied |

### Configuration examples

**DNS proxy in iOS and visionOS**:

This configuration sets up a DNS proxy using a Network Extension app, identifying the provider by its bundle ID.

```json
{
    "Type": "com.apple.configuration.network.dns-proxy",
    "Identifier": "EB13EE2B-5D63-4EBA-810F-5B81D07F5017",
    "ServerToken": "E180CA9A-F089-4FA3-BBDF-94CC159C4AE8",
    "Payload": {
        "VisibleName": "DNS Proxy",
        "AppBundleIdentifier": "com.example.mydnsproxyapp",
        "ProviderComposedIdentifier": "com.example.mydnsproxyapp.mydnsproxyprovider",
        "ProviderConfiguration": {
            "resolver": {
                "ipaddress": "9.9.9.9"
            }
        }
    }
}
```

**DNS proxy in macOS**:

This configuration sets up a DNS proxy using a Network Extension app, identifying the provider by its bundle ID and designated requirement.

```json
{
    "Type": "com.apple.configuration.network.dns-proxy",
    "Identifier": "6F2B8C1A-3D4E-4F5A-9B7C-8D9E0F1A2B3C",
    "ServerToken": "2C3D4E5F-6A7B-4C8D-9E0F-1A2B3C4D5E6F",
    "Payload": {
        "VisibleName": "DNS Proxy",
        "AppBundleIdentifier": "com.example.mydnsproxyapp",
        "ProviderComposedIdentifier": "com.example.mydnsproxyapp.mydnsproxyprovider {identifier \"com.example.mydnsproxyapp.mydnsproxyprovider\" and anchor apple generic and certificate leaf[subject.OU] = \"ABCDE12345\"}",
        "ProviderConfiguration": {
            "resolver": {
                "ipaddress": "9.9.9.9"
            }
        }
    }
}
```

## Topics

### Objects
- [object NetworkDNSProxyProviderConfigurationObject](./networkdnsproxyproviderconfigurationobject.md)
  The dictionary of vendor-specific configuration items.

## Properties

- `AppBundleIdentifier` (string) *(required)*: The bundle identifier of the app containing the DNS proxy network extension.
- `DNSProxyUUID` (string): A globally unique identifier for this DNS proxy configuration. The proxy processes DNS lookups traffic for managed apps with the same `DNSProxyUUID` in their app attributes. This key is required for user enrollment.

  Available: iOS 27+ | iPadOS 27+ | visionOS 27+
- `ProviderComposedIdentifier` (string): The identifier of the provider to use for this configuration. Useful for apps that contain more than one DNS proxy extension.

  In iOS and visionOS, the identifier is a bundle ID, for example, “com.example.app”.

  In macOS, the identifier is a composed identifier. The format of the composed identifier is either “Bundle-ID” or “Bundle-ID {Designated-Requirement}”. “Bundle-ID” is the bundle identifier string of the provider. “Designated-Requirement” is the designated requirement string the device uses to match the code signature of the provider. For example, “com.example.app” for the bundle ID format, or “com.example.app {anchor apple generic}” for the designated requirement format. The format of the designated requirement is defined in [Inside Code Signing Requirements](../Technotes/tn3127-inside-code-signing-requirements.md).
- `ProviderConfiguration` (NetworkDNSProxyProviderConfigurationObject): The dictionary of vendor-specific configuration items.
- `VisibleName` (string) *(required)*: The name of the DNS proxy configuration that the system displays on the device.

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

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/networkdnsproxy)*