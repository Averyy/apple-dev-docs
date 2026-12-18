# MTRDoorLockClusterGetCredentialStatusResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Get Credential Status command in the Door Lock cluster returns, which reports whether a credential exists and its user.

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
class MTRDoorLockClusterGetCredentialStatusResponseParams
```

```objc
@interface MTRDoorLockClusterGetCredentialStatusResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrdoorlockclustergetcredentialstatusresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var creatorFabricIndex: NSNumber?](./mtrdoorlockclustergetcredentialstatusresponseparams/creatorfabricindex.md)
- [var credentialExists: NSNumber](./mtrdoorlockclustergetcredentialstatusresponseparams/credentialexists.md)
- [var lastModifiedFabricIndex: NSNumber?](./mtrdoorlockclustergetcredentialstatusresponseparams/lastmodifiedfabricindex.md)
- [var nextCredentialIndex: NSNumber?](./mtrdoorlockclustergetcredentialstatusresponseparams/nextcredentialindex.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdoorlockclustergetcredentialstatusresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var userIndex: NSNumber?](./mtrdoorlockclustergetcredentialstatusresponseparams/userindex.md)
- [var credentialData: Data?](./mtrdoorlockclustergetcredentialstatusresponseparams/credentialdata.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdoorlockclustergetcredentialstatusresponseparams)*