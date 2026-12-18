# MTRCommissionerControlClusterReverseOpenCommissioningWindowParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Commission Node command in the Commissioner Control cluster returns, with values for opening a commissioning window.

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
class MTRCommissionerControlClusterReverseOpenCommissioningWindowParams
```

```objc
@interface MTRCommissionerControlClusterReverseOpenCommissioningWindowParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrcommissionercontrolclusterreverseopencommissioningwindowparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var commissioningTimeout: NSNumber](./mtrcommissionercontrolclusterreverseopencommissioningwindowparams/commissioningtimeout.md)
- [var discriminator: NSNumber](./mtrcommissionercontrolclusterreverseopencommissioningwindowparams/discriminator.md)
- [var iterations: NSNumber](./mtrcommissionercontrolclusterreverseopencommissioningwindowparams/iterations.md)
- [var pakePasscodeVerifier: Data](./mtrcommissionercontrolclusterreverseopencommissioningwindowparams/pakepasscodeverifier.md)
- [var salt: Data](./mtrcommissionercontrolclusterreverseopencommissioningwindowparams/salt.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrcommissionercontrolclusterreverseopencommissioningwindowparams)*