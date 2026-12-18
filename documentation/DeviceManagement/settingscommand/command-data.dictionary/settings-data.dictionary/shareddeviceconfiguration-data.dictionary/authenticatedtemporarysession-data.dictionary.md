# SettingsCommand.Command.Settings.SharedDeviceConfiguration.AuthenticatedTemporarySession

**Framework**: Device Management  
**Kind**: dictionary  
**Role**: Device Management Command

A dictionary that contains settings for the Authenticated Guest Mode. When turned on, a user can log in with their Managed Apple Account during a temporary session. The system removes the session data when the user logs out.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+

## Declaration

```
object SettingsCommand.Command.Settings.SharedDeviceConfiguration.AuthenticatedTemporarySession
```

## Properties

- `Enabled` (boolean) *(required)*: If `true`, the Shared iPad turns on Authenticated Guest Mode.
- `UseManagedAccountPasswordAsDevicePasscode` (boolean): If `true`, the device uses the password of the Managed Apple Account as the device passcode during Authenticated Guest Mode. This setting only supports Managed Apple Accounts that use native authentication, not federated authentication.

## See Also

### Objects
- [object SettingsCommand.Command.Settings.SharedDeviceConfiguration.AwaitUserConfiguration](./awaituserconfiguration-data.dictionary.md)
  Enables the user configuration Setup Assistant workflow.
- [object SettingsCommand.Command.Settings.SharedDeviceConfiguration.PasscodePolicy](./passcodepolicy-data.dictionary.md)
  A dictionary that contains passcode policies.


---

*[View on Apple Developer](https://developer.apple.com/documentation/devicemanagement/settingscommand/command-data.dictionary/settings-data.dictionary/shareddeviceconfiguration-data.dictionary/authenticatedtemporarysession-data.dictionary)*