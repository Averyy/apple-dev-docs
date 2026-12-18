# MTRThermostatClusterAtomicResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Atomic Request command in the Thermostat cluster returns, which carries the status of an atomic write.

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
class MTRThermostatClusterAtomicResponseParams
```

```objc
@interface MTRThermostatClusterAtomicResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrthermostatclusteratomicresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var attributeStatus: [Any]](./mtrthermostatclusteratomicresponseparams/attributestatus.md)
- [var statusCode: NSNumber](./mtrthermostatclusteratomicresponseparams/statuscode.md)
- [var timeout: NSNumber?](./mtrthermostatclusteratomicresponseparams/timeout.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrthermostatclusteratomicresponseparams)*