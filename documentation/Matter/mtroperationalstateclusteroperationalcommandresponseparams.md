# MTROperationalStateClusterOperationalCommandResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Pause, Stop, Start, and Resume commands in the Operational State cluster return, with the resulting error state.

**Availability**:
- iOS 17.4+
- iPadOS 17.4+
- Mac Catalyst 17.4+
- macOS 14.4+
- tvOS 17.4+
- visionOS 1.1+
- watchOS 10.4+

## Declaration

```swift
class MTROperationalStateClusterOperationalCommandResponseParams
```

```objc
@interface MTROperationalStateClusterOperationalCommandResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtroperationalstateclusteroperationalcommandresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var commandResponseState: MTROperationalStateClusterErrorStateStruct](./mtroperationalstateclusteroperationalcommandresponseparams/commandresponsestate.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtroperationalstateclusteroperationalcommandresponseparams)*