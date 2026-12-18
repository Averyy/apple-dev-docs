# MTRDoorLockClusterSetUserParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Set User command in the Door Lock cluster, which sets a user’s name, status, type, and credential rule on the lock.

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
class MTRDoorLockClusterSetUserParams
```

```objc
@interface MTRDoorLockClusterSetUserParams : NSObject
```

## Topics

### Instance Properties
- [var credentialRule: NSNumber?](./mtrdoorlockclustersetuserparams/credentialrule.md)
- [var operationType: NSNumber](./mtrdoorlockclustersetuserparams/operationtype.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrdoorlockclustersetuserparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdoorlockclustersetuserparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var userIndex: NSNumber](./mtrdoorlockclustersetuserparams/userindex.md)
- [var userName: String?](./mtrdoorlockclustersetuserparams/username.md)
- [var userStatus: NSNumber?](./mtrdoorlockclustersetuserparams/userstatus.md)
- [var userType: NSNumber?](./mtrdoorlockclustersetuserparams/usertype.md)
- [var userUniqueID: NSNumber?](./mtrdoorlockclustersetuserparams/useruniqueid-22tka.md)
- [var userUniqueId: NSNumber?](./mtrdoorlockclustersetuserparams/useruniqueid-22tje.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdoorlockclustersetuserparams)*