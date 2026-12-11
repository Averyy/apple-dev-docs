# OrgDevice

**Framework**: AppleBusinessAPI  
**Kind**: dictionary  
**Role**: Object

The data structure that represents an organization device resource.

**Availability**:
- Apple Business API 2.9+

## Declaration

```
object OrgDevice
```

## Topics

### Dictionaries
- [object OrgDevice.Attributes](./orgdevice/attributes-data.dictionary.md)
  Attributes that describe an organization device resource.
- [object OrgDevice.Relationships](./orgdevice/relationships-data.dictionary.md)
  The relationships you include in the request, and those that you can operate on.

## Properties

- `attributes` (OrgDevice.Attributes): The resource’s attributes.
- `id` (string) *(required)*: The opaque resource ID that uniquely identifies the resource.
- `links` (ResourceLinks): Navigational links that include the self-link.
- `relationships` (OrgDevice.Relationships): Navigational links to related data and included resource types and IDs.
- `type` (string) *(required)*: The resource type.

  **Allowed Values**: `orgDevices`

## See Also

### Objects and Data Types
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
- [object MdmCommandParams](./mdmcommandparams.md)
  Optional parameters for a device management command execution. The applicable parameters depend on the command type.
- [object MdmCommandStatusSummary](./mdmcommandstatussummary.md)
  An aggregate summary of the command execution status across all targeted devices.
- [object MdmCommandTarget](./mdmcommandtarget.md)
  A target device for a device management command execution.
- [object MdmPerDeviceStatus](./mdmperdevicestatus.md)
  The status of a command execution for a specific device.


---

*[View on Apple Developer](https://developer.apple.com/documentation/applebusinessapi/orgdevice)*