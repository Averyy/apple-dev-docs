# StatusAccountListExchangeGraphMigrationStateObject

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Object

The state of this account’s data migration from Exchange Web Services to the Microsoft Graph API. Each key is only present when the device reports a migration state for the corresponding data.

**Availability**:
- macOS 27.3+

## Declaration

```
object StatusAccountListExchangeGraphMigrationStateObject
```

## Properties

- `contacts` (string): The state of this account’s Contacts data migration, which has the following values:

  - `eligible`: The account is eligible to migrate, and the migration hasn’t started.
  - `converting`: The account is offline while the device converts its data in place.
  - `syncing`: The device is synchronizing the account with the Microsoft Graph API.
  - `migrated`: The migration completed successfully.
  - `skipped`: The account has no data to convert, so the migration can’t run.
  - `failed`: The migration failed, and the device re-downloads the account’s data.

  **Allowed Values**: `eligible`, `converting`, `syncing`, `migrated`, `skipped`, `failed`
- `mail` (string): The state of this account’s Mail data migration, which has the following values:

  - `eligible`: The account is eligible to migrate, and the migration hasn’t started.
  - `converting`: The account is offline while the device converts its data in place.
  - `syncing`: The device is synchronizing the account with the Microsoft Graph API.
  - `migrated`: The migration completed successfully.
  - `skipped`: The account has no data to convert, so the migration can’t run.
  - `failed`: The migration failed, and the device re-downloads the account’s data.

  **Allowed Values**: `eligible`, `converting`, `syncing`, `migrated`, `skipped`, `failed`
- `other` (string): The state of this account’s Calendars, Reminders, and Notes data migration, which has the following values:

  - `eligible`: The account is eligible to migrate, and the migration hasn’t started.
  - `converting`: The account is offline while the device converts its data in place.
  - `syncing`: The device is synchronizing the account with the Microsoft Graph API.
  - `migrated`: The migration completed successfully.
  - `skipped`: The account has no data to convert, so the migration can’t run.
  - `failed`: The migration failed, and the device re-downloads the account’s data.

  **Allowed Values**: `eligible`, `converting`, `syncing`, `migrated`, `skipped`, `failed`


---

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/statusaccountlistexchangegraphmigrationstateobject)*