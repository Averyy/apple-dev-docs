# StatusAccountListExchangeAccountObject

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Object

An Exchange account.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- visionOS 1.1+

## Declaration

```
object StatusAccountListExchangeAccountObject
```

## Topics

### Objects
- [object StatusAccountListExchangeGraphMigrationStateObject](./statusaccountlistexchangegraphmigrationstateobject.md)
  The state of this account’s data migration from Exchange Web Services to the Microsoft Graph API. Each key is only present when the device reports a migration state for the corresponding data.

## Properties

- `_removed` (boolean): If `true`, the device has removed the account and the status item object only contains this key and the `identifier` key.

  **Default**: `false`
- `are-calendars-enabled` (boolean): A Boolean value that indicates whether the Calendar app displays calendars and events for this account.
- `are-contacts-enabled` (boolean): A Boolean value that indicates whether the Contacts app displays contacts for this account.
- `are-notes-enabled` (boolean): A Boolean value that indicates whether the Notes app displays notes for this account.
- `are-reminders-enabled` (boolean): A Boolean value that indicates whether the Reminders app displays reminders for this account.
- `declaration-identifier` (string): The identifier of the declaration that installed the account. Only present if a declaration installed the account.
- `graph-migration-state` (StatusAccountListExchangeGraphMigrationStateObject): The state of this account’s data migration from Exchange Web Services to the Microsoft Graph API. Each key is only present when the device reports a migration state for the corresponding data.

  Available: macOS 27.3+
- `graph-support` (string): Indicates if the account’s mailbox supports the Microsoft Graph API. This key is present only for an account that uses Exchange Web Services. The support has the following values:

  - `unknown`: The device hasn’t classified the mailbox.
  - `supported`: The mailbox supports the Microsoft Graph API.
  - `unsupported`: The mailbox doesn’t support the Microsoft Graph API.

  The device can reclassify a mailbox later, so `unsupported` isn’t permanent.

  Available: macOS 27.3+

  **Allowed Values**: `unknown`, `supported`, `unsupported`
- `hostname` (string): The server host name for the account.
- `identifier` (string) *(required)*: The unique identifier for the account.
- `is-mail-enabled` (boolean): A Boolean value that indicates whether the Mail app displays mail for this account.
- `port` (integer): The server port for the account.
- `protocol-type` (string): The protocol the account uses to communicate with the Exchange server, with the following possible values:

  - `EAS`: Exchange ActiveSync
  - `EWS`: Exchange Web Services
  - `Graph`: Microsoft Graph API

  Available: iOS 27.3+ | iPadOS 27.3+ | macOS 27.3+ | visionOS 27.3+

  **Allowed Values**: `EAS`, `EWS`, `Graph`
- `username` (string): The user name for the account.
- `visible-name` (string): The name of the account.


---

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/statusaccountlistexchangeaccountobject)*