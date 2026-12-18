# MTRICDManagementClusterUnregisterClientParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Unregister Client command in the ICD Management cluster, which unregisters a client from the device.

**Availability**:
- iOS 18.4+
- iPadOS 18.4+
- Mac Catalyst 18.4+
- macOS 15.4+
- tvOS 18.4+
- visionOS 2.4+
- watchOS 11.4+

## Declaration

```swift
class MTRICDManagementClusterUnregisterClientParams
```

```objc
@interface MTRICDManagementClusterUnregisterClientParams : NSObject
```

## Topics

### Instance Properties
- [var checkInNodeID: NSNumber](./mtricdmanagementclusterunregisterclientparams/checkinnodeid.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtricdmanagementclusterunregisterclientparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtricdmanagementclusterunregisterclientparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var verificationKey: Data?](./mtricdmanagementclusterunregisterclientparams/verificationkey.md)

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)
### Conforms To
- [CVarArg](../Swift/cvararg.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Equatable](../Swift/equatable.md)
- [Hashable](../Swift/hashable.md)
- [NSCopying](../Foundation/nscopying.md)
- [NSObjectProtocol](../ObjectiveC/nsobjectprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtricdmanagementclusterunregisterclientparams)*