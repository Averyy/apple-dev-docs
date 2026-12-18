# MTRDoorLockClusterGetCredentialStatusParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The parameters of the Get Credential Status command in the Door Lock cluster, which retrieves the status of a credential by index.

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
class MTRDoorLockClusterGetCredentialStatusParams
```

```objc
@interface MTRDoorLockClusterGetCredentialStatusParams : NSObject
```

## Topics

### Instance Properties
- [var credential: MTRDoorLockClusterCredentialStruct](./mtrdoorlockclustergetcredentialstatusparams/credential.md)
- [var serverSideProcessingTimeout: NSNumber?](./mtrdoorlockclustergetcredentialstatusparams/serversideprocessingtimeout.md)
  Controls how much time, in seconds, we will allow for the server to process the command.
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdoorlockclustergetcredentialstatusparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdoorlockclustergetcredentialstatusparams)*