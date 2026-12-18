# MTRGeneralCommissioningClusterCommissioningCompleteResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Commissioning Complete command in the General Commissioning cluster returns, which carries an error code and debug text.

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
class MTRGeneralCommissioningClusterCommissioningCompleteResponseParams
```

```objc
@interface MTRGeneralCommissioningClusterCommissioningCompleteResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrgeneralcommissioningclustercommissioningcompleteresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var debugText: String](./mtrgeneralcommissioningclustercommissioningcompleteresponseparams/debugtext.md)
- [var errorCode: NSNumber](./mtrgeneralcommissioningclustercommissioningcompleteresponseparams/errorcode.md)
- [var timedInvokeTimeoutMs: NSNumber?](./mtrgeneralcommissioningclustercommissioningcompleteresponseparams/timedinvoketimeoutms.md)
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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrgeneralcommissioningclustercommissioningcompleteresponseparams)*