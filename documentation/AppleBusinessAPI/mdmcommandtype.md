# MdmCommandType

**Framework**: AppleBusinessAPI  
**Kind**: typealias  
**Role**: Type

Strings that represent the type of device management command to execute.

**Availability**:
- Apple Business API 2.9+

## Declaration

```
string MdmCommandType
```

## Possible Values

- `DEVICE_LOCK`
- `ERASE_DEVICE`
- `CLEAR_PASSCODE`
- `SET_RECOVERY_LOCK`
- `ROTATE_FILE_VAULT_KEY`
- `SET_FIRMWARE_PASSWORD`
- `ENABLE_LOST_MODE`
- `DISABLE_LOST_MODE`
- `PLAY_LOST_MODE_SOUND`

## Discussion

- Possible Values

  - DEVICE_LOCK: Lock a Mac or Apple Vision Pro with an optional message and phone number. Not available for devices with the `BYOD` enrollment type, while a lock is pending, or when the device is already locked.
  - ERASE_DEVICE: Erase all content and settings on the device. Not available for devices with the `BYOD` enrollment type, or while an erase is pending.
  - CLEAR_PASSCODE: Remove the passcode from a supervised iPhone or iPad. The device needs to have a passcode and an escrowed unlock token, and can’t be in Lost Mode. Not available for devices with the `BYOD` enrollment type.
  - SET_RECOVERY_LOCK: Set or change the recovery lock password on a Mac with Apple silicon.
  - ROTATE_FILE_VAULT_KEY: Rotate the FileVault recovery key on a Mac.
  - SET_FIRMWARE_PASSWORD: Set or change the firmware password on an Intel-based Mac.
  - ENABLE_LOST_MODE: Put a supervised iPhone or iPad in Lost Mode. Requires `message`, `phoneNumber`, or both. Not available for devices with the `BYOD` enrollment type.
  - DISABLE_LOST_MODE: Take an iPhone or iPad out of Lost Mode. Not available for devices with the `BYOD` enrollment type.
  - PLAY_LOST_MODE_SOUND: Play a sound on an iPhone or iPad that’s in Lost Mode. Not available for devices with the `BYOD` enrollment type.

## See Also

### Type Aliases
- [type OrgDeviceActivityType](./orgdeviceactivitytype.md)
  Strings that represent organization device activities.
- [type AppleCareCoveragePaymentType](./applecarecoveragepaymenttype.md)
  Strings that represent AppleCare coverage payment types.
- [type AppleCareCoverageStatus](./applecarecoveragestatus.md)
  Strings that represent AppleCare coverage status.
- [type UserStatus](./userstatus.md)
  Strings that represent user statuses.
- [type UserPhoneNumberType](./userphonenumbertype.md)
  Strings that represent phone number types.
- [type UserGroupStatus](./usergroupstatus.md)
  Strings that represent user group statuses.
- [type UserGroupType](./usergrouptype.md)
  Strings that represent user group types.
- [type SupportedOS](./supportedos.md)
  The supported operating systems for an app.
- [type BlueprintStatus](./blueprintstatus.md)
  The status of a Blueprint.
- [type ConfigurationType](./configurationtype.md)
  The type of Configuration profile.
- [type ConfigurationPlatform](./configurationplatform.md)
  The platform that a Configuration targets.
- [type Platform](./platform.md)
  A string that represents the platform of a device.
- [type ProductFamily](./productfamily.md)
  A string that represents the product family of a device.
- [type WebhookEventType](./webhookeventtype.md)
  Strings that represent the types of events a webhook can subscribe to.


---

*[View on Apple Developer](https://developer.apple.com/documentation/applebusinessapi/mdmcommandtype)*