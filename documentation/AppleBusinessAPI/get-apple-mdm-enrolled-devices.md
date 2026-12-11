# Get Devices Enrolled in Apple Device Management Service

**Framework**: AppleBusinessAPI  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Get a list of devices enrolled in Apple Device Management service.

**Availability**:
- Apple Business API 2.9+

### Example

**Request**:

```
curl "https://api-business.apple.com/v1/mdmDevices?filter[platform]=PLATFORM_MACOS&filter[isSupervised]=true&filter[osVersion][GTE]=15.0&fields[mdmDevices]=serialNumber,deviceName,productFamily,model,deviceCapacity&limit=100" \
    -H "Authorization: Bearer ${ACCESS_TOKEN}"
```

**Response**:

```json
{
    "data": [
        {
            "type": "mdmDevices",
            "id": "C02X1234ABCD",
            "attributes": {
                "serialNumber": "C02X1234ABCD",
                "deviceName": "MacBook Pro",
                "productFamily": "PRODUCT_FAMILY_MAC",
                "model": "Mac15,6",
                "deviceCapacity": "512GB"
            }
        },
        {
            "type": "mdmDevices",
            "id": "F4GH5678EFGH",
            "attributes": {
                "serialNumber": "F4GH5678EFGH",
                "deviceName": "Mac mini",
                "productFamily": "PRODUCT_FAMILY_MAC",
                "model": "Mac16,10",
                "deviceCapacity": "256GB"
            }
        }
    ],
    "links": {
        "self": "https://api-business.apple.com/v1/mdmDevices?filter[platform]=PLATFORM_MACOS&filter[isSupervised]=true&filter[osVersion][GTE]=15.0&fields[mdmDevices]=serialNumber,deviceName,productFamily,model,deviceCapacity&limit=100"
    },
    "meta": {
        "paging": {
            "total": 2
        }
    }
}
```

## Topics

### Responses
- [object MdmDevicesResponse](./mdmdevicesresponse.md)
  A response that contains a list of Apple devices enrolled in a device management service.

## Endpoint

`GET https://api-business.apple.com/v1/mdmDevices`

## Parameters

### Query Parameters

- `fields[mdmDevices]` ([string]): The fields to return for included related types. The response includes `installedAppCount` only when you specify it in this list.

  **Allowed Values**: `serialNumber`, `deviceName`, `productFamily`, `enrolledUserId`, `details`, `model`, `deviceCapacity`, `installedAppCount`
- `limit` (integer): The number of included related resources to return.

  **Maximum**: `1000`
- `cursor` (string): A pagination cursor to retrieve the next page of results.
- `filter[serialNumber]` ([string]): Filter by the serial number of the device.
- `filter[deviceName]` ([string]): Filter by the name of the device.
- `filter[productFamily]` ([string]): Filter by the product family of the device.

  **Allowed Values**: `PRODUCT_FAMILY_UNKNOWN`, `PRODUCT_FAMILY_IPAD`, `PRODUCT_FAMILY_IPOD`, `PRODUCT_FAMILY_IPHONE`, `PRODUCT_FAMILY_APPLE_TV`, `PRODUCT_FAMILY_MAC`, `PRODUCT_FAMILY_WATCH`, `PRODUCT_FAMILY_VISION`
- `filter[modelName]` ([string]): Filter by the marketing model name of the device.
- `filter[model]` ([string]): Filter by the model identifier of the device.
- `filter[osVersion]` ([string]): Filter by the operating system version of the device.
- `filter[osVersion][GT]` (string): Filter for devices with an OS version greater than the specified value.
- `filter[osVersion][GTE]` (string): Filter for devices with an OS version greater than or equal to the specified value.
- `filter[osVersion][LT]` (string): Filter for devices with an OS version less than the specified value.
- `filter[osVersion][LTE]` (string): Filter for devices with an OS version less than or equal to the specified value.
- `filter[osVersionIsRelease]` ([string]): Filter by whether the OS version is a release version.
- `filter[platform]` ([string]): Filter by the platform of the device. For possible values, see [`Platform`](./platform.md).

  **Allowed Values**: `PLATFORM_MACOS`, `PLATFORM_IOS`, `PLATFORM_TVOS`, `PLATFORM_VISIONOS`
- `filter[deviceCapacity]` ([string]): Filter by the storage capacity of the device.
- `filter[enrollmentType]` ([string]): Filter by the enrollment type of the device. Possible values are `ORGO`, `UAORGO`, and `BYOD`. Values are case-sensitive.
- `filter[udid]` ([string]): Filter by the unique device identifier (UDID) of the device.
- `filter[buildVersion]` ([string]): Filter by the build version of the device’s operating system.
- `filter[isSupervised]` ([string]): Filter by whether the device is supervised.
- `filter[isAppleSilicon]` ([string]): Filter by whether the device uses Apple silicon.
- `filter[isMultiUser]` ([string]): Filter by whether the device is in multi-user mode.
- `filter[isSystemIntegrityProtectionEnabled]` ([string]): Filter by whether System Integrity Protection is enabled on the device.
- `filter[isFirewallEnabled]` ([string]): Filter by whether the firewall is enabled on the device.
- `filter[isFileVaultEnabled]` ([string]): Filter by whether FileVault is enabled on the device.
- `filter[lastCheckIn]` ([string]): Filter by the date and time the device last checked in.
- `filter[lastCheckIn][GT]` (string): Filter for devices with a last check-in time after the specified value.
- `filter[lastCheckIn][GTE]` (string): Filter for devices with a last check-in time at or after the specified value.
- `filter[lastCheckIn][LT]` (string): Filter for devices with a last check-in time before the specified value.
- `filter[lastCheckIn][LTE]` (string): Filter for devices with a last check-in time at or before the specified value.
- `filter[lastEnrollment]` ([string]): Filter by the date and time of the device’s last enrollment.
- `filter[lastEnrollment][GT]` (string): Filter for devices with a last enrollment time after the specified value.
- `filter[lastEnrollment][GTE]` (string): Filter for devices with a last enrollment time at or after the specified value.
- `filter[lastEnrollment][LT]` (string): Filter for devices with a last enrollment time before the specified value.
- `filter[lastEnrollment][LTE]` (string): Filter for devices with a last enrollment time at or before the specified value.
- `filter[availableDeviceCapacityInBytes]` ([string]): Filter by available device storage capacity in bytes.
- `filter[availableDeviceCapacityInBytes][GT]` (string): Filter for devices with available capacity greater than the specified value.
- `filter[availableDeviceCapacityInBytes][GTE]` (string): Filter for devices with available capacity greater than or equal to the specified value.
- `filter[availableDeviceCapacityInBytes][LT]` (string): Filter for devices with available capacity less than the specified value.
- `filter[availableDeviceCapacityInBytes][LTE]` (string): Filter for devices with available capacity less than or equal to the specified value.
- `filter[deviceCapacityInBytes]` ([string]): Filter by total device storage capacity in bytes.
- `filter[deviceCapacityInBytes][GT]` (string): Filter for devices with total capacity greater than the specified value.
- `filter[deviceCapacityInBytes][GTE]` (string): Filter for devices with total capacity greater than or equal to the specified value.
- `filter[deviceCapacityInBytes][LT]` (string): Filter for devices with total capacity less than the specified value.
- `filter[deviceCapacityInBytes][LTE]` (string): Filter for devices with total capacity less than or equal to the specified value.
- `filter[bundleId]` ([string]): Filter by the bundle identifier of an installed app.
- `filter[appName]` ([string]): Filter by the name of an installed app.
- `filter[appVersion]` ([string]): Filter by the version of an installed app.
- `filter[appVersion][GT]` (string): Filter for devices with an app version greater than the specified value.
- `filter[appVersion][GTE]` (string): Filter for devices with an app version greater than or equal to the specified value.
- `filter[appVersion][LT]` (string): Filter for devices with an app version less than the specified value.
- `filter[appVersion][LTE]` (string): Filter for devices with an app version less than or equal to the specified value.

## Responses

- `200` OK (`MdmDevicesResponse`, `application/json`)
- `400` Bad Request (`ErrorResponse`, `application/json`): An error occurred with your request.
- `401` Unauthorized (`ErrorResponse`, `application/json`)
- `403` Forbidden (`ErrorResponse`, `application/json`): Request not authorized.
- `429` (`ErrorResponse`, `application/json`): **Too Many Requests**

## See Also

### Devices
- [Get Organization Devices](./get-org-devices.md)
  Get a list of devices in an organization that enroll using Automated Device Enrollment.
- [Get Device Information](./get-orgdevice-information.md)
  Get information about a device in an organization.
- [Get AppleCare coverage Information for a Device](./get-all-applecare-coverage-for-an-orgdevice.md)
  Get a list of AppleCare coverage resources for an organization device.
- [Get Details for a Device Enrolled in Apple Device Management Service](./get-the-details-for-apple-mdm-enrolled-device.md)
  Get detailed information about a device enrolled in Apple Device Management service.


---

*[View on Apple Developer](https://developer.apple.com/documentation/applebusinessapi/get-apple-mdm-enrolled-devices)*