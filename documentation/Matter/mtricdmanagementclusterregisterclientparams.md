# MTRICDManagementClusterRegisterClientParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Register Client command in the Intermittently Connected Device (ICD) Management cluster, which registers a client.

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
class MTRICDManagementClusterRegisterClientParams
```

```objc
@interface MTRICDManagementClusterRegisterClientParams : NSObject
```

## Topics

### Instance Properties
- [var checkInNodeID: NSNumber](./mtricdmanagementclusterregisterclientparams/checkinnodeid.md)
- [var clientType: NSNumber](./mtricdmanagementclusterregisterclientparams/clienttype.md)
- [var key: Data](./mtricdmanagementclusterregisterclientparams/key.md)
- [var monitoredSubject: NSNumber](./mtricdmanagementclusterregisterclientparams/monitoredsubject.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtricdmanagementclusterregisterclientparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtricdmanagementclusterregisterclientparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var verificationKey: Data?](./mtricdmanagementclusterregisterclientparams/verificationkey.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtricdmanagementclusterregisterclientparams)*