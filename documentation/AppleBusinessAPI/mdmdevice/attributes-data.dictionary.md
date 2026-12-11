# MdmDevice.Attributes

**Framework**: AppleBusinessAPI  
**Kind**: dictionary  
**Role**: Object

The attributes for a device management service enrolled device resource.

**Availability**:
- Apple Business API 2.9+

## Declaration

```
object MdmDevice.Attributes
```

## Properties

- `deviceCapacity` (string): The storage capacity of the device, as a human-readable string.
- `deviceName` (string): The name of the device.
- `enrolledUserId` (string): The unique identifier of the user enrolled with the device.
- `installedAppCount` (integer): The number of apps installed on the device. The response includes this field only when you specify it in `fields[mdmDevices]`.
- `model` (string): The model identifier of the device.
- `productFamily` (string): The product family of the device.
- `serialNumber` (string): The serial number of the device.


---

*[View on Apple Developer](https://developer.apple.com/documentation/applebusinessapi/mdmdevice/attributes-data.dictionary)*