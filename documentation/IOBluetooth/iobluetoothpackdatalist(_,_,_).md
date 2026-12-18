# IOBluetoothPackDataList(_:_:_:)

**Framework**: IOBluetooth  
**Kind**: func  
**Role**: Function

Packs data into a buffer according to a printf-style format string and a variable argument list.

**Availability**:
- macOS

## Declaration

```swift
func IOBluetoothPackDataList(_ ioBuffer: UnsafeMutableRawPointer!, _ inFormat: UnsafePointer<CChar>!, _ inArgs: CVaListPointer) -> Int
```

```c
extern long IOBluetoothPackDataList(void *ioBuffer, const char *inFormat, va_list inArgs);
```

## Return Value

Number of bytes packed or -1 if an error occurred.

## Discussion

This function is the `va_list` variant of [`IOBluetoothPackData`](./iobluetoothpackdata.md). See that function for the supported format characters.

Raw values packed with the `b`, `h`, `t`, and `w` format characters have their bytes packed into the buffer from left to right, even on little-endian systems. For example, the value 0x12345678 is packed as 0x12 0x34 0x56 0x78. To get little-endian order in the buffer, byte swap the value on all systems before you pass it to this function.

## Parameters

- `ioBuffer`: Ptr to buffer to receive packed data.
- `inFormat`: Printf-Style format string controlling how the data is packed.
- `inArgs`: A `va_list` containing the parameters to pack, in the order the format string describes them.

## See Also

### Functions
- [func IOBluetoothNSStringFromDeviceAddressColon(UnsafePointer<BluetoothDeviceAddress>!) -> String!](./iobluetoothnsstringfromdeviceaddresscolon%28_%29.md)
  Creates a string from a Bluetooth device address, using colons as separators.
- [func IOBluetoothUnpackDataList(Int, UnsafeRawPointer!, UnsafePointer<CChar>!, CVaListPointer) -> Int](./iobluetoothunpackdatalist%28_,_,_,_%29.md)
  Unpacks data from a buffer into variables according to a printf-style format string and a variable argument list.
- [OBEXSessionGetAvailableCommandPayloadLength](./obexsessiongetavailablecommandpayloadlength.md)
  Gets space available for your data for a particular command response you are trying to send.


---

*[View on Apple Developer](https://developer.apple.com/documentation/iobluetooth/iobluetoothpackdatalist(_:_:_:))*