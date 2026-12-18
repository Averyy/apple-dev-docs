# MTRTimeSynchronizationClusterSetTimeZoneResponseParams

**Framework**: Matter  
**Kind**: class  
**Role**: Class

The response that the Set Time Zone command in the Time Synchronization cluster returns, which indicates whether the node needs a DST offset.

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
class MTRTimeSynchronizationClusterSetTimeZoneResponseParams
```

```objc
@interface MTRTimeSynchronizationClusterSetTimeZoneResponseParams : NSObject
```

## Topics

### Initializers
- [init(responseValue: [String : Any]) throws](./mtrtimesynchronizationclustersettimezoneresponseparams/init%28responsevalue%29.md)
  Creates an instance from a response-value dictionary.
### Instance Properties
- [var dstOffsetRequired: NSNumber](./mtrtimesynchronizationclustersettimezoneresponseparams/dstoffsetrequired.md)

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

*[View on Apple Developer](https://developer.apple.com/documentation/matter/mtrtimesynchronizationclustersettimezoneresponseparams)*