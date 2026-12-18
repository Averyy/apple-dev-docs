# MTRDoorLockClusterSetCredentialParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Set Credential command in the Door Lock cluster, which sets a credential, such as a PIN or fingerprint, for a user.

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
class MTRDoorLockClusterSetCredentialParams
```

```objc
@interface MTRDoorLockClusterSetCredentialParams : NSObject
```

## Topics

### Instance Properties
- [var credential: MTRDoorLockClusterCredentialStruct](./mtrdoorlockclustersetcredentialparams/credential.md)
- [var credentialData: Data](./mtrdoorlockclustersetcredentialparams/credentialdata.md)
- [var operationType: NSNumber](./mtrdoorlockclustersetcredentialparams/operationtype.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrdoorlockclustersetcredentialparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdoorlockclustersetcredentialparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var userIndex: NSNumber?](./mtrdoorlockclustersetcredentialparams/userindex.md)
- [var userStatus: NSNumber?](./mtrdoorlockclustersetcredentialparams/userstatus.md)
- [var userType: NSNumber?](./mtrdoorlockclustersetcredentialparams/usertype.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdoorlockclustersetcredentialparams)*