# Execute a Device Management Command

**Framework**: AppleBusinessAPI  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Send a device management command to one or more devices.

**Availability**:
- Apple Business API 2.9+

## Overview

Specify the command type, target devices by serial number, and any command-specific parameters. The response includes the command execution ID and the number of devices that accepted or rejected the command.

> **Note**: The `targets`, `commandType`, and `channel` attributes are required.

> ❗ **Important**: While a device is in Lost Mode, it rejects other device management commands with error 12078 until Lost Mode is disabled.

### Example

**Request**:

```
curl -X POST "https://api-business.apple.com/v1/mdmCommandExecutions" \
    -H "Authorization: Bearer ${ACCESS_TOKEN}" \
    -H "Content-Type: application/json" \
    -d '{
      "data": {
        "type": "mdmCommandExecutions",
        "attributes": {
          "commandType": "DEVICE_LOCK",
          "channel": "DEVICE",
          "targets": [
            { "serialNumber": "DNQG1234ABCD" },
            { "serialNumber": "FVFX5678EFGH" }
          ],
          "commandParam": {
            "message": "This device has been locked by your administrator.",
            "phoneNumber": "1-800-555-0199"
          }
        }
      }
    }'
```

**Response**:

```json
{
  "data": {
    "type": "mdmCommandExecutions",
    "id": "A3C7E49F18DB4B2FA6D8E91C53720BDE",
    "attributes": {
      "commandType": "DEVICE_LOCK",
      "channel": "DEVICE",
      "devicesAccepted": 2,
      "devicesRejected": 0
    },
    "links": {
      "self": "https://api-business.apple.com/v1/mdmCommandExecutions/A3C7E49F18DB4B2FA6D8E91C53720BDE"
    }
  },
  "links": {
    "self": "https://api-business.apple.com/v1/mdmCommandExecutions/A3C7E49F18DB4B2FA6D8E91C53720BDE"
  }
}
```

## Topics

### Responses
- [object MdmCommandExecutionResponse](./mdmcommandexecutionresponse.md)
  A response that contains a single device management command execution resource.

## Endpoint

`POST https://api-business.apple.com/v1/mdmCommandExecutions`

## Request Body

**Content-Type**: `application/json`  
**Type**: `MdmCommandExecutionCreateRequest`

## Responses

- `201` Created (`MdmCommandExecutionResponse`, `application/json`)
- `400` Bad Request (`ErrorResponse`, `application/json`): An error occurred with your request.
- `401` Unauthorized (`ErrorResponse`, `application/json`)
- `403` Forbidden (`ErrorResponse`, `application/json`): Request not authorized.
- `409` Conflict (`ErrorResponse`, `application/json`): Request entity error(s).
- `422` (`ErrorResponse`, `application/json`): Unprocessable request entity error(s).
- `429` (`ErrorResponse`, `application/json`): **Too Many Requests**

## See Also

### MDM Command Executions
- [Get Device Management Command Execution Status](./get-mdmcommandexecution-information.md)
  Get the status and results of a device management command execution.


---

*[View on Apple Developer](https://developer.apple.com/documentation/applebusinessapi/create-a-mdmcommandexecution)*