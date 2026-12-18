# MTRDoorLockClusterSetCredentialResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Set Credential command in the Door Lock cluster returns, which reports the status of setting the credential.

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
class MTRDoorLockClusterSetCredentialResponseParams
```

```objc
@interface MTRDoorLockClusterSetCredentialResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrdoorlockclustersetcredentialresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var nextCredentialIndex: NSNumber?](./mtrdoorlockclustersetcredentialresponseparams/nextcredentialindex.md)
- [var status: NSNumber](./mtrdoorlockclustersetcredentialresponseparams/status.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrdoorlockclustersetcredentialresponseparams/timedinvoketimeoutms.md)
  Controls whether the command is a timed command (using Timed Invoke).
- [var userIndex: NSNumber?](./mtrdoorlockclustersetcredentialresponseparams/userindex.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrdoorlockclustersetcredentialresponseparams)*