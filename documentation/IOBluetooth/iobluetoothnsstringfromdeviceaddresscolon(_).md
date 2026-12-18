# IOBluetoothNSStringFromDeviceAddressColon(_:)

**Framework**: IOBluetooth  
**Kind**: func  
**Role**: Function

Creates a string from a Bluetooth device address, using colons as separators.

**Availability**:
- macOS

## Declaration

```swift
func IOBluetoothNSStringFromDeviceAddressColon(_ deviceAddress: UnsafePointer<BluetoothDeviceAddress>!) -> String!
```

```c
extern NSString *IOBluetoothNSStringFromDeviceAddressColon(const BluetoothDeviceAddress *deviceAddress);
```

## Return Value

A string that represents the address, or `nil` if `deviceAddress` is `NULL`.

## Discussion

The string uses the format `00:11:22:33:44:55`.

## Parameters

- `deviceAddress`: A Bluetooth address.

## See Also

### Functions
- [func IOBluetoothPackDataList(UnsafeMutableRawPointer!, UnsafePointer<CChar>!, CVaListPointer) -> Int](./iobluetoothpackdatalist%28_,_,_%29.md)
  Packs data into a buffer according to a printf-style format string and a variable argument list.
- [func IOBluetoothUnpackDataList(Int, UnsafeRawPointer!, UnsafePointer<CChar>!, CVaListPointer) -> Int](./iobluetoothunpackdatalist%28_,_,_,_%29.md)
  Unpacks data from a buffer into variables according to a printf-style format string and a variable argument list.
- [OBEXSessionGetAvailableCommandPayloadLength](./obexsessiongetavailablecommandpayloadlength.md)
  Gets space available for your data for a particular command response you are trying to send.


---

*[View on Apple Developer](https://developer.apple.com/documentation/iobluetooth/iobluetoothnsstringfromdeviceaddresscolon(_:))*