# MTREnergyEVSEModeClusterChangeToModeResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Change To Mode command in the Energy EVSE Mode cluster returns, which carries a status and optional status text.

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
class MTREnergyEVSEModeClusterChangeToModeResponseParams
```

```objc
@interface MTREnergyEVSEModeClusterChangeToModeResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrenergyevsemodeclusterchangetomoderesponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var status: NSNumber](./mtrenergyevsemodeclusterchangetomoderesponseparams/status.md)
- [var statusText: String?](./mtrenergyevsemodeclusterchangetomoderesponseparams/statustext.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrenergyevsemodeclusterchangetomoderesponseparams)*