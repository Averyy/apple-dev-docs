# AccountExchange

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Object

The declaration to configure an Exchange account.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 13.0+
- visionOS 1.1+

## Declaration

```
object AccountExchange
```

## Discussion

Specify `com.apple.configuration.account.exchange` as the declaration type.

### Updating accounts

When the device applies an updated configuration to an existing account, the device has to recreate the account (remove the old one and add a new one) when significant properties of the account change. That process discards any data in the existing account, and the new account reloads the data from the server. The device does an in-place account update when there are no changes to the significant properties, and it preserves the existing account data. The device recreates the account when updating if any of the following significant properties in the configuration change:

For `EAS`:

- `HostName`
- the user name

For `EWS`:

- `HostName`
- `Port`
- `Path`
- `ExternalHostName`
- `ExternalPort`
- `External Path`
- the user name

For `Graph`:

- the user name

The user name is `UserName` in `AuthenticationCredentialsAssetReference`, or `EmailAddress` in `UserIdentityAssetReference` when the configuration has no credential asset.

### Transition account profiles to declarative device management

A declarative account configuration can take control of an account installed using a profile payload, provided the accounts are the same. This avoids the need to first remove the profile and its account, before installing the declarative equivalent. Only accounts installed using device management can be migrated.

The device detects if an account configuration can be migrated by comparing properties of the new account configuration with those of any accounts of the same type installed using a profile. Control is only migrated to declarative device management when there is exactly one match for the account properties. The account properties checked are:

- `EmailAddress` in `UserIdentityAssetReference`

When declarative device management takes control of an account, the following occurs:

1. The existing account is updated in-place with the configuration properties, without loss of account data or the need to resend account data.
2. Any attempt to update the account via the profile payload fails.
3. Removing the profile doesn’t remove an account controlled by declarative device management.

### Configuration availability

|  |  |
| --- | --- |
| Allowed in supervised enrollment | iOS, macOS, Shared iPad, visionOS |
| Allowed in device enrollment | iOS, Shared iPad, visionOS |
| Allowed in user enrollment | iOS, macOS, Shared iPad, visionOS |
| Allowed in local enrollment | iOS, macOS, Shared iPad, visionOS |
| Allowed in system scope | iOS, visionOS |
| Allowed in user scope | macOS, Shared iPad |
| Apply | Multiple configurations are applied separately |

### Configuration example

This configuration sets up a Microsoft Exchange account.

```json
{
    "Type": "com.apple.configuration.account.exchange",
    "Identifier": "EB13EE2B-5D63-4EBA-810F-5B81D07F5017",
    "ServerToken": "E180CA9A-F089-4FA3-BBDF-94CC159C4AE8",
    "Payload": {
        "VisibleName": "Work Exchange",
        "HostName": "exchange.example.com",
        "EnabledProtocolTypes": [
            "EAS",
            "EWS"
        ],
        "UserIdentityAssetReference": "CB3E6C7F-2318-437B-8A9E-D50C69376DE4",
        "AuthenticationCredentialsAssetReference": "64BF8F5C-8CFD-40AA-9082-A0B594D4E100",
        "LockMailService": true,
        "NotesServiceActive": false,
        "LockNotesService": true
    }
}
```

## Topics

### Objects
- [object AccountExchangeOAuthObject](./accountexchangeoauthobject.md)
  The configuration settings for OAuth for this account.
- [object AccountExchangeSMIMEObject](./accountexchangesmimeobject.md)
  Settings for S/MIME. Applicable for “EAS” only.

## Properties

- `AuthenticationCredentialsAssetReference` (string): The identifier of an asset declaration that contains the credentials for this account to authenticate with an Exchange server. Set the corresponding asset type to `CredentialUserNameAndPassword`.
- `AuthenticationIdentityAssetReference` (string): The identifier of a credential asset declaration that contains the identity that this account requires to authenticate with the Exchange server.
- `CalendarServiceActive` (boolean): If `true`, activates the calendar service for this account.

  **Default**: `true`
- `ContactsServiceActive` (boolean): If `true`, activates the address book service for this account.

  **Default**: `true`
- `EnabledProtocolTypes` ([string]) *(required)*: The set of protocol types to enable on the Exchange server, in order of preference. This is an array of unique strings with possible values:

  - `EAS:` Exchange ActiveSync
  - `EWS:` Exchange Web Services
  - `Graph:` Microsoft Graph

  If the device supports one or more of the listed protocol types, it sets up an account for the first supported type.

  If the device doesn’t support any of the listed protocol types, it doesn’t set up an account and the system reports an error.

  **Allowed Values**: `EAS`, `EWS`, `Graph`
- `External Path` (string): The external path of the EWS server. The system uses this only when this declaration has an `ExternalHostName` value. Applicable for “EWS” only.

  Available: macOS 13+
- `ExternalHostName` (string): The external hostname of the EWS server (or IP address). Applicable for “EWS” only.

  Available: macOS 13+
- `ExternalPort` (integer): The external port number of the EWS server. The system uses this only when this declaration has an `ExternalHostName` value. Applicable for “EWS” only.

  Available: macOS 13+
- `HostName` (string): The IP address or fully qualified domain name (FQDN) of the Exchange host.
- `LockCalendarService` (boolean): If `true`, the system prevents the user from changing the status of the calendar service for this account. Applicable for “EAS” only.

  Available: iOS 15+ | iPadOS 15+ | visionOS 1.1+

  **Default**: `false`
- `LockContactsService` (boolean): If `true`, the system prevents the user from changing the status of the address book service for this account. Applicable for “EAS” only.

  Available: iOS 15+ | iPadOS 15+ | visionOS 1.1+

  **Default**: `false`
- `LockMailService` (boolean): If `true`, the system prevents the user from changing the status of the mail service for this account. Applicable for “EAS” only.

  Available: iOS 15+ | iPadOS 15+ | visionOS 1.1+

  **Default**: `false`
- `LockNotesService` (boolean): If `true`, the system prevents the user from changing the status of the notes service for this account. Applicable for “EAS” only.

  Available: iOS 15+ | iPadOS 15+ | visionOS 1.1+

  **Default**: `false`
- `LockRemindersService` (boolean): If `true`, the system prevents the user from changing the status of the reminders service for this account. Applicable for “EAS” only.

  Available: iOS 15+ | iPadOS 15+ | visionOS 1.1+

  **Default**: `false`
- `MailServiceActive` (boolean): If `true`, the system activates the mail service for this account.

  **Default**: `true`
- `NotesServiceActive` (boolean): If `true`, the system activates the notes service for this account.

  **Default**: `true`
- `OAuth` (AccountExchangeOAuthObject): The configuration settings for OAuth for this account.
- `Path` (string): The path of the EWS server. The system uses this only when this declaration has a `HostName` value. Applicable for “EWS” only.

  Available: macOS 13+
- `Port` (integer): The port number of the EWS server. The system uses this only when this declaration has a `HostName` value. Applicable for “EWS” only.

  Available: macOS 13+
- `RemindersServiceActive` (boolean): If `true`, the system activates the reminders service for this account.

  **Default**: `true`
- `SMIME` (AccountExchangeSMIMEObject): Settings for S/MIME. Applicable for “EAS” only.

  Available: iOS 17+ | iPadOS 17+ | visionOS 1.1+
- `UserIdentityAssetReference` (string): The identifier of an asset declaration that contains the user identity for this account. The corresponding asset must be of type `UserIdentity`.
- `VisibleName` (string): The name that apps show to the user for this Exchange account. If not present, the system generates a suitable default.

## See Also

### Configurations
- [object AccessibilitySettings](./accessibilitysettings.md)
  The declaration to configure accessibility settings.
- [object AccountCalDAV](./accountcaldav.md)
  The declaration to configure a Calendar account.
- [object AccountCardDAV](./accountcarddav.md)
  The declaration to configure a Contacts account.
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
- [object ExtensibleSSO](./extensiblesso.md)
  The declaration to configure Extensible Single Sign-On.


---

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/accountexchange)*