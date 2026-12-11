# MdmDeviceDetail.Attributes

**Framework**: AppleBusinessAPI  
**Kind**: dictionary  
**Role**: Object

The attributes for a device management service enrolled device detail resource.

**Availability**:
- Apple Business API 2.9+

## Declaration

```
object MdmDeviceDetail.Attributes
```

## Properties

- `availableDeviceCapacityInBytes` (int64): The available storage capacity of the device, in bytes.
- `bluetoothMacAddress` (string): The Bluetooth MAC address of the device.
- `buildVersion` (string): The build version of the device’s operating system.
- `deviceCapacityInBytes` (int64): The total storage capacity of the device, in bytes.
- `deviceEraseStatus` (DeviceEraseStatus): The erase status of the device.
- `deviceLockStatus` (DeviceLockStatus): The lock status of the device.
- `deviceModel` (string): The model of the device.
- `deviceName` (string): The name of the device.
- `ethernetMacAddress` (string): The Ethernet MAC address of the device.
- `imei` ([string]): The IMEI numbers of the device.
- `installedApps` ([InstalledApp]): The list of apps installed on the device, up to 100 apps. The response includes this field only when you specify it in `fields[mdmDeviceDetails]`.
- `isAppleSilicon` (boolean): A Boolean value indicating whether the device uses Apple silicon.
- `isDeclarativeManagementEnabled` (boolean): A Boolean value indicating whether declarative management is enabled on the device.
- `isFileVaultEnabled` (boolean): A Boolean value indicating whether FileVault is enabled on the device.
- `isFirewallEnabled` (boolean): A Boolean value indicating whether the firewall is enabled on the device.
- `isMultiUser` (boolean): A Boolean value indicating whether the device is in multi-user mode.
- `isSupervised` (boolean): A Boolean value indicating whether the device is supervised.
- `isSystemIntegrityProtectionEnabled` (boolean): A Boolean value indicating whether System Integrity Protection is enabled on the device.
- `isUserApprovedMdm` (boolean): A Boolean value indicating whether the device has user-approved MDM enrollment.
- `lastCheckInDateTime` (date-time): The date and time the device last checked in.
- `lastEnrollment` (date-time): The date and time of the device’s last enrollment.
- `lostModeStatus` (LostModeStatus): The lost mode status of the device.
- `meid` ([string]): The Mobile Equipment Identifier numbers of the device.
- `osVersion` (string): The operating system version of the device.
- `platform` (string): The platform of the device.
- `serialNumber` (string): The serial number of the device.
- `storageFreeCapacity` (integer): The free storage capacity of the device, in gigabytes. Deprecated: use `availableDeviceCapacityInBytes` instead.
- `storageTotalCapacity` (integer): The total storage capacity of the device, in gigabytes. Deprecated: use `deviceCapacityInBytes` instead.
- `udid` (string): The unique device identifier (UDID) of the device.
- `wifiMacAddress` (string): The Wi-Fi MAC address of the device.


---

*[View on Apple Developer](https://developer.apple.com/documentation/applebusinessapi/mdmdevicedetail/attributes-data.dictionary)*