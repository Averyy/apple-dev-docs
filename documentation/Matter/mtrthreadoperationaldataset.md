# MTRThreadOperationalDataset

**Framework**: Matter  
**Kind**: class  
**Role**: Class

**Availability**:
- iOS 16.1+
- iPadOS 16.1+
- Mac Catalyst 16.1+
- macOS 13.0+
- tvOS 16.1+
- visionOS 1.0+
- watchOS 9.1+

## Declaration

```swift
class MTRThreadOperationalDataset
```

```objc
@interface MTRThreadOperationalDataset : NSObject
```

## Topics

### Initializers
- [init?(data: Data)](./mtrthreadoperationaldataset/init%28data%29.md)
- [init?(networkName: String, extendedPANID: Data, masterKey: Data, PSKc: Data, channel: UInt16, panID: Data)](./mtrthreadoperationaldataset/init%28networkname,extendedpanid,masterkey,pskc,channel,panid%29-4hjuw.md)
- [init?(networkName: String, extendedPANID: Data, masterKey: Data, psKc: Data, channelNumber: NSNumber, panID: Data)](./mtrthreadoperationaldataset/init%28networkname,extendedpanid,masterkey,pskc,channelnumber,panid%29-6yo4j.md)
- [init?(networkName: String, extendedPANID: Data, masterKey: Data, PSKc: Data, channelNumber: NSNumber, panID: Data)](./mtrthreadoperationaldataset/init%28networkname,extendedpanid,masterkey,pskc,channelnumber,panid%29-7gvm7.md)
- [init?(networkName: String, extendedPANID: Data, masterKey: Data, psKc: Data, channel: UInt16, panID: Data)](./mtrthreadoperationaldataset/init%28networkname,extendedpanid,masterkey,pskc,channel,panid%29-9aloc.md)
### Instance Properties
- [var channel: UInt16](./mtrthreadoperationaldataset/channel.md)
- [var channelNumber: NSNumber](./mtrthreadoperationaldataset/channelnumber.md)
  The Thread network channel.  Always an unsigned 16-bit integer.
- [var extendedPANID: Data](./mtrthreadoperationaldataset/extendedpanid.md)
  The Thread Network extendended PAN ID
- [var masterKey: Data](./mtrthreadoperationaldataset/masterkey.md)
  The 16 byte Master Key
- [var networkName: String](./mtrthreadoperationaldataset/networkname.md)
  The Thread Network name
- [var panID: Data](./mtrthreadoperationaldataset/panid.md)
  A uint16_t stored as 2-bytes in host order representing the Thread PAN ID
- [var psKc: Data](./mtrthreadoperationaldataset/pskc.md)
  The Thread PSKc
### Instance Methods
- [func data() -> Data](./mtrthreadoperationaldataset/data%28%29.md)
### Default Implementations
- [MTRThreadOperationalDataset Implementations](./mtrthreadoperationaldataset/mtrthreadoperationaldataset-implementations.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrthreadoperationaldataset)*