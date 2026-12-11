# Get Device Management Command Execution Status

**Framework**: AppleBusinessAPI  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Get the status and results of a device management command execution.

**Availability**:
- Apple Business API 2.9+

## Overview

Use this endpoint to poll the status of a previously submitted command execution. The response includes per-device status, an aggregate status summary, and any errors reported by devices.

### Example

**Request**:

```
curl "https://api-business.apple.com/v1/mdmCommandExecutions/{id}" \
    -H "Authorization: Bearer ${ACCESS_TOKEN}"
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
      "createdDateTime": "2026-09-15T14:30:00Z",
      "statusSummary": {
        "total": 2,
        "pending": 0,
        "acknowledged": 1,
        "error": 1
      },
      "perDeviceStatus": [
        {
          "serialNumber": "DNQG1234ABCD",
          "status": "Acknowledged",
          "respondedAtDateTime": "2026-09-15T14:31:12Z"
        },
        {
          "serialNumber": "FVFX5678EFGH",
          "status": "Error",
          "respondedAtDateTime": "2026-09-15T14:31:45Z",
          "errorChain": [
            {
              "localizedDescription": "The device is not supervised.",
              "errorCode": 12064,
              "errorDomain": "MCMDMErrorDomain"
            }
          ]
        }
      ]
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

`GET https://api-business.apple.com/v1/mdmCommandExecutions/{id}`

## Parameters

### Path Parameters

- `id` (string) *(required)*: The unique identifier for the command execution.

### Query Parameters

- `fields[mdmCommandExecutions]` ([string]): The fields to return for the resource.

  **Allowed Values**: `commandType`, `channel`, `devicesAccepted`, `devicesRejected`, `error`, `createdDateTime`, `statusSummary`, `perDeviceStatus`

## Responses

- `200` OK (`MdmCommandExecutionResponse`, `application/json`)
- `400` Bad Request (`ErrorResponse`, `application/json`): An error occurred with your request.
- `401` Unauthorized (`ErrorResponse`, `application/json`)
- `403` Forbidden (`ErrorResponse`, `application/json`): Request not authorized.
- `404` Not Found (`ErrorResponse`, `application/json`)
- `429` (`ErrorResponse`, `application/json`): **Too Many Requests**

## See Also

### MDM Command Executions
- [Execute a Device Management Command](./create-a-mdmcommandexecution.md)
  Send a device management command to one or more devices.


---

*[View on Apple Developer](https://developer.apple.com/documentation/applebusinessapi/get-mdmcommandexecution-information)*