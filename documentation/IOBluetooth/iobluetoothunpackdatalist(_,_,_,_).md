# IOBluetoothUnpackDataList(_:_:_:_:)

**Framework**: IOBluetooth  
**Kind**: func  
**Role**: Function

Unpacks data from a buffer into variables according to a printf-style format string and a variable argument list.

**Availability**:
- macOS

## Declaration

```swift
func IOBluetoothUnpackDataList(_ inBufferSize: Int, _ inBuffer: UnsafeRawPointer!, _ inFormat: UnsafePointer<CChar>!, _ inArgs: CVaListPointer) -> Int
```

```c
extern long IOBluetoothUnpackDataList(ByteCount inBufferSize, const void *inBuffer, const char *inFormat, va_list inArgs);
```

## Return Value

Number of bytes unpacked or -1 if an error occurred.

## Discussion

This function is the `va_list` variant of [`IOBluetoothUnpackData`](./iobluetoothunpackdata.md). See that function for the supported format characters.

## Parameters

- `inBufferSize`: Size of buffer to unpack data from.
- `inBuffer`: Ptr to buffer to unpack data from.
- `inFormat`: Printf-Style format string controlling how the data is unpacked.
- `inArgs`: A `va_list` containing the pointers that receive the unpacked data, in the order the format string describes them.

## See Also

### Functions
- [func IOBluetoothNSStringFromDeviceAddressColon(UnsafePointer<BluetoothDeviceAddress>!) -> String!](./iobluetoothnsstringfromdeviceaddresscolon%28_%29.md)
  Creates a string from a Bluetooth device address, using colons as separators.
- [func IOBluetoothPackDataList(UnsafeMutableRawPointer!, UnsafePointer<CChar>!, CVaListPointer) -> Int](./iobluetoothpackdatalist%28_,_,_%29.md)
  Packs data into a buffer according to a printf-style format string and a variable argument list.
- [OBEXSessionGetAvailableCommandPayloadLength](./obexsessiongetavailablecommandpayloadlength.md)
  Gets space available for your data for a particular command response you are trying to send.


---

*[View on Apple Developer](https://developer.apple.com/documentation/iobluetooth/iobluetoothunpackdatalist(_:_:_:_:))*