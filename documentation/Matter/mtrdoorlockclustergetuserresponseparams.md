# MTRDoorLockClusterGetUserResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Get User command in the Door Lock cluster returns, which carries a user’s name, status, type, and credentials.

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
class MTRDoorLockClusterGetUserResponseParams
```

```objc
@interface MTRDoorLockClusterGetUserResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrdoorlockclustergetuserresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var creatorFabricIndex: NSNumber?](./mtrdoorlockclustergetuserresponseparams/creatorfabricindex.md)
- [var credentialRule: NSNumber?](./mtrdoorlockclustergetuserresponseparams/credentialrule.md)
- [var credentials: [Any]?](./mtrdoorlockclustergetuserresponseparams/credentials.md)
- [var lastModifiedFabricIndex: NSNumber?](./mtrdoorlockclustergetuserresponseparams/lastmodifiedfabricindex.md)
- [var nextUserIndex: NSNumber?](./mtrdoorlockclustergetuserresponseparams/nextuserindex.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdoorlockclustergetuserresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var userIndex: NSNumber](./mtrdoorlockclustergetuserresponseparams/userindex.md)
- [var userName: String?](./mtrdoorlockclustergetuserresponseparams/username.md)
- [var userStatus: NSNumber?](./mtrdoorlockclustergetuserresponseparams/userstatus.md)
- [var userType: NSNumber?](./mtrdoorlockclustergetuserresponseparams/usertype.md)
- [var userUniqueID: NSNumber?](./mtrdoorlockclustergetuserresponseparams/useruniqueid-761ye.md)
- [var userUniqueId: NSNumber?](./mtrdoorlockclustergetuserresponseparams/useruniqueid-761xi.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdoorlockclustergetuserresponseparams)*