# MdmCommandParams

**Framework**: AppleBusinessAPI  
**Kind**: dictionary  
**Role**: Object

Optional parameters for a device management command execution. The applicable parameters depend on the command type.

**Availability**:
- Apple Business API 2.9+

## Declaration

```
object MdmCommandParams
```

## Properties

- `message` (string): A message to display on the device Lock Screen. Applies to `DEVICE_LOCK` and `ENABLE_LOST_MODE`. `ENABLE_LOST_MODE` requires `message`, `phoneNumber`, or both.
- `phoneNumber` (string): A phone number to display on the device Lock Screen. Applies to `DEVICE_LOCK` and `ENABLE_LOST_MODE`.
- `newPassword` (string): The new password to set. Applies to `SET_RECOVERY_LOCK` and `SET_FIRMWARE_PASSWORD`.
- `currentPassword` (string): The current password, if one is already set. Applies to `SET_RECOVERY_LOCK` and `SET_FIRMWARE_PASSWORD`.
- `preserveDataPlan` (boolean): Whether to preserve the cellular data plan when erasing the device. Applies to `ERASE_DEVICE`.
- `disallowProximitySetup` (boolean): Whether to prevent the erased device from using proximity setup. Applies to `ERASE_DEVICE`.
- `keyType` (string): The type of FileVault key to rotate. Applies to `ROTATE_FILE_VAULT_KEY`.
- `password` (string): A password value. Applies to `SET_FIRMWARE_PASSWORD`.
- `footnote` (string): A footnote to display on the device Lock Screen. Applies to `ENABLE_LOST_MODE`.

## See Also

### Objects and Data Types
- [object OrgDevice](./orgdevice.md)
  The data structure that represents an organization device resource.
- [object OrgDeviceResponse](./orgdeviceresponse.md)
  A response that contains a single organization device resource.
- [object OrgDevicesResponse](./orgdevicesresponse.md)
  A response that contains a list of organization device resources.
- [object OrgDeviceAssignedServerLinkageResponse](./orgdeviceassignedserverlinkageresponse.md)
  The data and links that describe the relationship between the resources.
- [object MdmDevice](./mdmdevice.md)
  The data structure that represents a device management service enrolled device resource.
- [object MdmDeviceResponse](./mdmdeviceresponse.md)
  A response that contains a list of Apple devices enrolled in a device management service.
- [object MdmDevicesResponse](./mdmdevicesresponse.md)
  A response that contains a list of Apple devices enrolled in a device management service.
- [object MdmDeviceDetail](./mdmdevicedetail.md)
  The data structure that represents the detailed information for a device management service enrolled device resource.
- [object MdmDeviceDetailResponse](./mdmdevicedetailresponse.md)
  A response that contains the detailed information for an Apple device enrolled in a device management service.
- [object MdmCommandExecution](./mdmcommandexecution.md)
  The data structure that represents a device management command execution resource.
- [object MdmCommandExecutionResponse](./mdmcommandexecutionresponse.md)
  A response that contains a single device management command execution resource.
- [object MdmCommandExecutionCreateRequest](./mdmcommandexecutioncreaterequest.md)
  The request body you use to execute a device management command.
- [object MdmCommandStatusSummary](./mdmcommandstatussummary.md)
  An aggregate summary of the command execution status across all targeted devices.
- [object MdmCommandTarget](./mdmcommandtarget.md)
  A target device for a device management command execution.
- [object MdmPerDeviceStatus](./mdmperdevicestatus.md)
  The status of a command execution for a specific device.


---

*[View on Apple Developer](https://developer.apple.com/documentation/applebusinessapi/mdmcommandparams)*